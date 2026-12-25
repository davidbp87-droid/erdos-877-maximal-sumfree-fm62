#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
int N; uint64_t nodes=0, ALL;
uint64_t dfs(int i,uint64_t A,uint64_t S,uint64_t excl,uint64_t B){
 nodes++;
 if(i>N) return (excl & ~B)==0;
 uint64_t U=excl & ~B;
 if(U){
   uint64_t future=ALL & (~0ULL<<i);
   uint64_t cand=future & ~excl & ~S;
   while(U){int x=__builtin_ctzll(U);U&=U-1;
     int can=0;
     if(2*x>=i && 2*x<=N && !(excl>>(2*x)&1) && !(S>>(2*x)&1)) can=1;
     else if( ((cand>>x) & ~excl & ALL & ~1ULL) ) can=1;
     if(!can) return 0;
   }
 }
 uint64_t r=0;
 int can=!(S>>i&1) && !(2*i<=N&&(A>>(2*i)&1));
 if(can && ((A>>i)&A)) can=0;
 if(can){
   uint64_t S2=S,B2=B,Ab=A;
   while(Ab){int b=__builtin_ctzll(Ab);Ab&=Ab-1;
     if(i+b<=N){S2|=1ULL<<(i+b);B2|=1ULL<<(i+b);}
     if(i>b) B2|=1ULL<<(i-b);
     if(b>i) B2|=1ULL<<(b-i);
   }
   if(2*i<=N){S2|=1ULL<<(2*i);B2|=1ULL<<(2*i);}
   if(i%2==0) B2|=1ULL<<(i/2);
   r+=dfs(i+1,A|(1ULL<<i),S2,excl,B2);
 }
 r+=dfs(i+1,A,S,excl|(1ULL<<i),B);
 return r;
}
int main(int argc,char**argv){int lo=atoi(argv[1]),hi=atoi(argv[2]);
 for(N=lo;N<=hi;N++){nodes=0;ALL=((1ULL<<(N+1))-2);uint64_t r=dfs(1,0,0,0,0);
 printf("n=%d fm=%llu nodes=%llu\n",N,(unsigned long long)r,(unsigned long long)nodes);fflush(stdout);} }
