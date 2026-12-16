#pragma once
#include "columns.hpp"
constexpr int BW=32;
struct alignas(64) Row{
 float f[32];
 float& operator[](int i){return f[i];}
 const float& operator[](int i)const{return f[i];}
 void zero(){memset(f,0,sizeof f);}
 void fill(float v){for(int i=0;i<32;i++)f[i]=v;}
 float sum()const{float r=0;for(int i=0;i<32;i++)r+=f[i];return r;}
 void norm(){float m=1.f/max(sum(),1.e-20f);for(auto &v:f)v*=m;}
 void accum(float scale,const Row&other){for(int j=0;j<32;j++)f[j]+=scale*other[j];}
 float dot(const Row&x)const{float s=0;for(int i=0;i<32;i++)s+=x[i]*f[i];return s;}
};
struct Arc{
 int src,dst,rank,col,len,x,y;
 double w=1, mass=0, post=0;
 double base=0;
};
struct Layout{
 int w,n,h,l,s,ns,pinned;
 vector<Arc> arcs;
 int first[BW+1],st[BW+2];
 double mlt[BW],ps[BW][BW],last[BW][BW],shape[BW];
 double F[320],G[320],N[40];
 void init(int W,int n_,int pin,const Key&ref,int known,RNG&r){
  w=W;n=n_;h=n/w;l=n%w;s=w-l;pinned=pin;
  int id[34][34];ns=0;
  for(int i=0;i<=w;i++){
    st[i]=ns;
    for(int j=max(0,i-s);j<=min(i,l);j++)id[i][j]=ns++;
  }
  st[w+1]=ns;assert(ns<320);arcs.clear();
  int pinnedcol[BW],pinnedrank[BW];fill_n(pinnedcol,w,-1);fill_n(pinnedrank,w,-1);
  if(pin>=0){pinnedcol[pin]=0;pinnedrank[0]=pin;}
  if(known>0&&known<30&&ref.w==w){
    for(int t=1;t<known;t++){
     int j=r.pick(w);while(pinnedcol[j]>=0)j=r.pick(w);
     pinnedcol[j]=ref.a[j];pinnedrank[ref.a[j]]=j;
    }
  }
  for(int i=0;i<w;i++){
   first[i]=arcs.size();
   for(int j=max(0,i-s);j<=min(i,l);j++){
    int from=id[i][j],pos=i*h+j;
    for(int k=0;k<w;k++){
     int lg=k<l;
     if((lg&&j==l)||(!lg&&i-j==s))continue;
     if((pinnedcol[i]>=0&&pinnedcol[i]!=k)||(pinnedrank[k]>=0&&pinnedrank[k]!=i))continue;
     if(known==40&&ref.w==w&&(ref.a[i]<l)!=lg)continue;
     arcs.push_back({from,id[i+1][j+lg],i,k,h+lg,k,pos});
    }
   }
  }
  first[w]=arcs.size();fill_n(mlt,w,1.);
  memset(last,0,sizeof last);memset(ps,0,sizeof ps);
 }
 double run(int rounds,double reinforce,double damp=.78){
  double sums[BW]={},logZ=0;
  for(auto &a:arcs) a.base=a.w / max(.004,1.-reinforce*last[a.rank][a.col]);
  for(int it=0;it<rounds;it++){
   fill_n(F,ns,0.);fill_n(G,ns,0.);F[0]=1.;G[ns-1]=1.;
   for(int i=0;i<w;i++){
    for(int k=first[i];k<first[i+1];k++){
     Arc&a=arcs[k];a.mass=a.base*mlt[a.col];F[a.dst]+=F[a.src]*a.mass;
    }
    double ss=0.;for(int u=st[i+1];u<st[i+2];u++)ss+=F[u];
    N[i]=ss;
    for(int u=st[i+1];u<st[i+2];u++)F[u]/=ss;
   }
   fill_n(sums,w,0.);
   for(int i=w-1;i>=0;i--){
    double inv=1./N[i];
    for(int k=first[i];k<first[i+1];k++){
     Arc&a=arcs[k];double z=a.mass*G[a.dst]*inv;G[a.src]+=z;
     a.post=F[a.src]*z;sums[a.col]+=a.post;
    }
   }
   if(it+1==rounds)break;
   for(int j=0;j<w;j++)mlt[j]=clamp(mlt[j]*pow(max(sums[j],.000001),-damp),1.e-25,1.e25);
   double mx=*max_element(mlt,mlt+w);for(int j=0;j<w;j++)mlt[j]/=mx;
  }
  for(int j=0;j<w;j++)logZ+=log(N[j]/mlt[j]);
  memset(ps,0,sizeof ps);fill_n(shape,w,0.);
  for(auto &a:arcs){ps[a.rank][a.col]+=a.post;if(a.col<l)shape[a.rank]+=a.post;}
  for(int i=0;i<w;i++)for(int j=0;j<w;j++)last[i][j]=ps[i][j];
  return logZ;
 }
 Key key()const{
  Key k;k.w=w;fill_n(k.a,w,-1);bool used[BW]={};
  for(int a=0;a<w;a++){
   int im=-1,jm=-1;double z=-1;
   for(int i=0;i<w;i++)if(k.a[i]<0)for(int j=0;j<w;j++)if(!used[j]&&ps[i][j]>z){im=i;jm=j;z=ps[i][j];}
   assert(jm>=0);k.a[im]=jm;used[jm]=1;
  }
  return k;
 }
 double truth(const Key& t)const{
   double u=0;if(t.w!=w)return 0;
   for(int i=0;i<w;i++)u+=ps[i][t.a[i]];
   return u;
 }
 int hit(const Key&t)const{
  if(t.w!=w)return 0;
  Key k=key();int x=0;for(int i=0;i<w;i++)x+=k.a[i]==t.a[i];return x;
 }
 double certainty()const{double u=0;for(int i=0;i<w;i++)u+=*max_element(ps[i],ps[i]+w);return u;}
};
