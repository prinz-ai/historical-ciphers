#pragma once
#include<bits/stdc++.h>
using namespace std;
constexpr int MAXL=660,MAXW=55;
struct RNG{
 uint64_t s;
 RNG(uint64_t seed=9):s(seed?seed:7){for(int i=0;i<10;i++)next();}
 uint32_t next(){s^=s<<13;s^=s>>7;s^=s<<17;return s>>20;}
 int pick(int n){return ((uint64_t)next()*n)>>32;}
 double u(){return (next()+0.5)*2.3283064365386963e-10;}
 double expo(){return -log(u());}
};
using Byte=unsigned char;
struct Key{
 int w, a[MAXW];
 void reset(int m){w=m;iota(a,a+w,0);}
 void random(int m,RNG&r){reset(m);for(int i=w;i>=2;--i)swap(a[i-1],a[r.pick(i)]);}
 string str()const{string s;for(int i=0;i<w;i++)s+=char(65+a[i]);return s;}
 void parse(string s){w=s.size();for(int j=0;j<w;j++)a[j]=s[j]-65;}
 void mutate(RNG&r,int rest=0){
  int i=r.pick(w),j=r.pick(w-1);if(j>=i)j++;
  int type=r.pick(100);
  if(type<46+rest){swap(a[i],a[j]);return;}
  if(i>j)swap(i,j);
  if(type<67){int n=1+min({j-i-1,w-1-j,r.pick(5)});for(int k=0;k<n;k++)swap(a[i+k],a[j+k]);}
  else if(type<92){int pos=r.pick(j-i)+i+1;rotate(a+i,a+pos,a+j+1);}
  else if(type<96)reverse(a+i,a+1+j);
  else {int delta=1+r.pick(w-1);for(int l=0;l<w;l++){int t=a[l]+delta;a[l]=t>=w?t-w:t;}}
 }
 void decipher(const Byte *__restrict in,Byte *__restrict out,int n)const{
  int u=0;for(int j=0;j<w;j++)for(int k=a[j];k<n;k+=w)out[k]=in[u++];
 }
 void encipher(const Byte *__restrict in,Byte *__restrict out,int n)const{
  int u=0;for(int j=0;j<w;j++)for(int k=a[j];k<n;k+=w)out[u++]=in[k];
 }
};
inline void settext(Byte *z,const string &s){for(int i=0;i<s.size();i++)z[i]=tolower(s[i])-'a';}
inline string readtext(const Byte*z,int n){string u;for(int i=0;i<n;i++)u+=char('a'+z[i]);return u;}
inline double now(){return chrono::duration<double>(chrono::steady_clock::now().time_since_epoch()).count();}
