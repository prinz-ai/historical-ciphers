#include "layout.hpp"
#include <omp.h>
// Belief propagation for a three-stage irregular columnar transposition with imperfect clear copies.
struct BP{
 Layout a,b,d;
 int n,loops=6,cycle=0;
 float err=.12,beta=.9,dmp=.54,reinforce=.40,jitter=0;
 Row freq,invf;
 Byte p[MAXL],c[MAXL];
 Row U[MAXL],V[MAXL],mU[MAXL],mV[MAXL],xU[MAXL],xV[MAXL],isU[MAXL],isV[MAXL];
 vector<float> pairval,base;
 Key X,Y,Z;
 void init(string t,string s,int A,int B,int D,int px,int py,int pz,int test,RNG&r){
  n=s.size();while(t.size()<n)t+='x';
  settext(p,t);settext(c,s);for(int j=0;j<n;j++)if(s[j]=='?')c[j]=26;freq.fill(.04);
  for(int j=0;j<n;j++){freq[p[j]]+=.5;if(c[j]<26)freq[c[j]]+=.5;}
  freq.norm();for(int j=0;j<32;j++)invf[j]=1.f/freq[j];
  a.init(A,n,px,X,test==41?40:test,r);b.init(B,n,py,Y,test==41?0:test,r);d.init(D,n,pz,Z,test==41?40:test,r);
  pairval.resize(n*n);base.assign(n*n,0.);
  for(auto &h:b.arcs)for(int j=0;j<h.len;j++)base[(h.x+j*b.w)*n+h.y+j]=1.;
  for(int j=0;j<n;j++){
    U[j]=V[j]=freq;mU[j].fill(1);mV[j].fill(1);
  }
  cycle=0;
 }
 template<bool plain>
 double outer(Layout&q,Row*msg,Row*out,Row*pr,RNG&r){
  for(auto&h:q.arcs){
   double t=1;
   if constexpr(plain){
    for(int j=0;j<h.len;j++)t*=msg[h.y+j][p[h.x+j*q.w]];
   }else for(int j=0;j<h.len;j++)if(c[h.y+j]<26)t*=msg[h.x+j*q.w][c[h.y+j]];
   h.w=clamp(beta==1?t:pow(t,beta),1e-34,1e34);
   if(jitter)h.w*=exp((r.u()+r.u()+r.u()-1.5)*2*jitter);
  }
  double z=q.run(loops,reinforce);
  for(int i=0;i<n;i++)pr[i].zero();
  for(auto&h:q.arcs){
   if(h.post<1.e-20)continue;
   float t=h.post;
   if constexpr(plain){
    for(int j=0;j<h.len;j++)pr[h.y+j][p[h.x+j*q.w]]+=t;
   }else for(int j=0;j<h.len;j++)pr[h.x+j*q.w][c[h.y+j]]+=t;
  }
  for(int i=0;i<n;i++){
   for(int l=0;l<32;l++)if(pr[i][l]&&l!=26)pr[i][l]/=beta==1?msg[i][l]:pow(msg[i][l],beta);
   if constexpr(!plain){float skip=pr[i][26];pr[i][26]=0;if(skip>0)pr[i].accum(skip,freq);}
   pr[i].norm();
   out[i]=pr[i];
  }
  return z;
 }
 double middle(RNG&r){
  for(int i=0;i<n;i++)for(int j=0;j<32;j++){
    isU[i][j]=err+(1.-err)*U[i][j]*invf[j];
    isV[i][j]=err+(1.-err)*V[i][j]*invf[j];
  }
  // Each distinct U,V pair may occur at more than one tiling boundary.
  for(auto&h:b.arcs){
   double t=1;
   for(int j=0,x=h.x,y=h.y;j<h.len;j++,x+=b.w,y++){
    float u=U[x].dot(isV[y]);
    pairval[x*n+y]=u;t*=u;
   }
   h.w=clamp(beta==1?t:pow(t,beta),1e-34,1e34);
   if(jitter)h.w*=exp((r.u()+r.u()+r.u()-1.5)*2*jitter);
  }
  double z=b.run(loops,reinforce);
  for(int i=0;i<n;i++){xU[i].zero();xV[i].zero();}
  for(auto &h:b.arcs)if(h.post>1.e-16){
   float w=h.post;
   for(int j=0,x=h.x,y=h.y;j<h.len;j++,x+=b.w,y++){
    float v=w/pairval[x*n+y];
    xU[x].accum(v,isV[y]);xV[y].accum(v,isU[x]);
   }
  }
  for(int i=0;i<n;i++){
    float a=1.f/max(1.e-15f,freq.dot(xU[i])),b=1.f/max(1.e-15f,freq.dot(xV[i]));
    for(int j=0;j<32;j++){
      mU[i][j]=(1.f-dmp)*mU[i][j]+dmp*a*xU[i][j];
      mV[i][j]=(1.f-dmp)*mV[i][j]+dmp*b*xV[i][j];
    }
  }
  return z;
 }
 double step(RNG&r){
   double u=outer<true>(a,mU,U,xU,r),v=outer<false>(d,mV,V,xV,r),t=middle(r);
   cycle++;
   return u+v+t;
 }
 double tr()const{return a.truth(X)+b.truth(Y)+d.truth(Z);}
 int hit()const{return a.hit(X)+b.hit(Y)+d.hit(Z);}
 double cert()const{return a.certainty()+b.certainty()+d.certainty();}
 int check(string*keys=nullptr)const{
  Key A=a.key(),B=b.key(),D=d.key();Byte u[MAXL],v[MAXL];
  A.encipher(p,u,n);B.encipher(u,v,n);D.encipher(v,u,n);
  int s=0;for(int i=0;i<n;i++)s+=u[i]==c[i];
  if(keys)*keys=A.str()+" "+B.str()+" "+D.str();
  return s;
 }
};
struct Answer{
 int check=-1,besthit=0;string keys;double cert=0,besttr=0;
 bool operator<(const Answer&r)const{return check<r.check;}
};
#ifndef BP_LIBRARY
int main(int argc,char**argv){
 // reps cycles test beta eps damping boost noise repeats verbose seed [n step]
 int reps=atoi(argv[1]),iters=atoi(argv[2]),test=atoi(argv[3]);float beta=atof(argv[4]),eps=atof(argv[5]),dmp=atof(argv[6]),boost=atof(argv[7]),jit=atof(argv[8]);
 int loops=atoi(argv[9]),verbose=atoi(argv[10]),seed=atoi(argv[11]),base=argc>12?atoi(argv[12]):3,step=argc>13?atoi(argv[13]):0;
 string name,p,c,ax,by,cz;int a,b,d;
 while(cin>>name>>p>>c>>a>>b>>d>>ax>>by>>cz){
  int n=c.size();double t0=now();bool real=ax=="?";vector<Answer> out(reps);
  #pragma omp parallel for schedule(dynamic)
  for(int t=0;t<reps;t++){
   RNG r(seed+8934717ULL*t+n+102*a+1191*b+71829*d);
   auto obj=make_unique<BP>();BP &w=*obj;
   w.X.parse(ax);w.Y.parse(by);w.Z.parse(cz);
   int x=real?base-1:(int)ax.find('A'),y=real?base-1+step:(int)by.find('A'),z=real?base-1+2*step:(int)cz.find('A');
   if(!base||test<0)x=y=z=-1;
   w.init(p,c,a,b,d,x,y,z,test,r);
   w.dmp=dmp;w.reinforce=boost;w.loops=loops;Answer ans;
   for(int it=0;it<iters;it++){
    float phase=it*1.f/max(1,iters-1);
    w.beta=beta>0?beta:(.62f-min(phase*2.f,1.f)*(beta+.62f));
    w.err=eps>0?eps:(.40f-min(phase*1.7f,1.f)*(eps+.4f));
    w.jitter=jit*(1.-min(phase*1.35f,1.f));
    double l=w.step(r);
    if(it%3==0||it==iters-1||verbose){
     int sc=w.check();double tr=w.tr();int hit=w.hit();
     if(sc>ans.check){ans.check=w.check(&ans.keys);ans.cert=w.cert();}
     ans.besthit=max(ans.besthit,hit);ans.besttr=max(ans.besttr,tr);
     if(verbose&&t==0)cerr<<it<<" "<<fixed<<setprecision(3)<<l<<" "<<tr<<" "<<hit<<" "<<sc<<" "<<w.cert()<<" ("<<w.a.truth(w.X)<<" "<<w.b.truth(w.Y)<<" "<<w.d.truth(w.Z)<<")\n";
     if(sc==n)break;
    }
   }
   out[t]=ans;
  }
  sort(out.rbegin(),out.rend());auto &q=out[0];
  double truth=0;int hi=0,cnt=0;
  for(auto&r:out){hi=max(hi,r.besthit);cnt+=r.besthit>(a+b+d)*.39;truth=max(truth,r.besttr);}
  cout<<fixed<<setprecision(2)<<name<<" "<<a<<" "<<b<<" "<<d<<" "<<q.check<<" "<<hi<<" "<<truth<<" "<<cnt<<" "<<q.keys<<" "<<q.cert<<" "<<now()-t0<<endl;
 }
 return 0;
}
#endif
