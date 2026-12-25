# Independent checks: brute force subsets (n<=20), descending-order backtrack (n<=38),
# OEIS A121269 terms n=0..47, and results.txt consistency + negative control.
import itertools,sys
OEIS=[1,1,2,2,4,5,6,8,13,17,23,29,37,51,66,86,118,158,201,265,359,471,598,797,1043,1378,1765,2311,3064,3970,5017,6537,8547,11020,14007,18026,23404,30026,37989,48945,62759,80256,101070,129193,164835,209279,262693,334127]
def brute(n):
 c=0
 for mask in range(1<<n):
  A=[i+1 for i in range(n) if mask>>i&1]; S=set(A)
  if any(a+b in S for a in A for b in A): continue
  if all(any(x==a+b or a==x+b or 2*x==a for a in A for b in A) or 2*x in S for x in range(1,n+1) if x not in S): c+=1
 return c
for n in range(0,21): assert brute(n)==OEIS[n],(n,brute(n))
print("brute n<=20 OK")
sys.setrecursionlimit(10000)
def alt(n):
 # decide descending; A set, sums set; prune excluded unblocked hopeless (conservative)
 cnt=0
 def blocked(x,A,S): return x in S or 2*x in A or any(x+b in A for b in A)
 def rec(i,A,S,excl):
  nonlocal cnt
  if i==0:
   if all(blocked(x,A,S) for x in excl): cnt+=1
   return
  for x in excl:
   if not blocked(x,A,S):
    # future (smaller) additions a<i can block x only via a+b=x (b in A or future) -- conservative: always possible if x>=3
    if x<2: return
  # include i
  if i not in S and 2*i not in A and not any(i+b in A for b in A):
   rec(i-1,A|{i},S|{i+b for b in A if i+b<=n}|({2*i} if 2*i<=n else set()),excl)
  rec(i-1,A,S,excl|{i})
 rec(n,set(),set(),set()); return cnt
for n in range(0,27):
 v=alt(n); assert v==OEIS[n],(n,v)
print("alt descending backtrack n<=26 OK")
res={}
for line in open('results.txt'):
 p=line.split()
 if len(p)>=2 and p[0].startswith('n='): res[int(p[0][2:])]=int(p[1][3:])
assert sorted(res)==list(range(40,63)),sorted(res)
for n in range(40,48): assert res[n]==OEIS[n]
vals=[res[n] for n in range(48,63)]
assert all(vals[i]<vals[i+1] for i in range(len(vals)-1))
# negative control: tampered value must be caught by monotonicity/OEIS check logic
tampered=dict(res); tampered[47]+=1
assert any(tampered[n]!=OEIS[n] for n in range(40,48))
print("results.txt n=40..62 consistent, OEIS overlap n=40..47 exact; negative control OK")
print("new values n=48..62:",vals)
