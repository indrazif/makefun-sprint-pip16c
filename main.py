import os,sys
from math import gcd,isqrt,prod
# primes below 1000 by sieve; P = their product for one-shot batch gcd
sv=bytearray(b"\x01")*1000
for i in range(2,32):
 if sv[i]:sv[i*i:1000:i]=b"\x00"*len(sv[i*i:1000:i])
sv[0]=sv[1]=0
PR=[i for i in range(2,1000) if sv[i]]
P=prod(PR)
def ip(n):
 d=n-1;s=(d&-d).bit_length()-1;d>>=s
 for a in(2,325,9375,28178,450775,9780504,1795265022):
  a%=n
  if a<2:continue
  x=pow(a,d,n)
  if x==1 or x==n-1:continue
  for _ in range(s-1):
   x=x*x%n
   if x==n-1:break
  else:return 0
 return 1
def rho(n):
 y=2;c=1;m=256
 while 1:
  g=r=q=1
  while g<2:
   x=y
   for _ in range(r):y=(y*y+c)%n
   k=0
   while k<r and g<2:
    z=y
    for _ in range(min(m,r-k)):
     y=(y*y+c)%n;q=q*(x-y)%n
    g=gcd(q,n);k+=m
   r*=2
  if g==n:
   g=1
   while g<2:z=(z*z+c)%n;g=gcd(x-z,n)
  if g<n:return g
  c+=2;y=c+1
def fac(n,o):
 while n>1:
  g=gcd(n,P)
  if g>1:
   for p in PR:
    if p*p>n:
     if n>1:o[n]=o.get(n,0)+1
     return
    while n%p<1:o[p]=o.get(p,0)+1;n//=p
   continue
  if ip(n):o[n]=o.get(n,0)+1;return
  r=isqrt(n)
  if r*r==n:fac(r,o);fac(r,o);return
  d=rho(n);fac(d,o);n//=d
def sig(x):
 o={};fac(x,o);t=1
 for p,e in o.items():t*=(p**(e+1)-1)//(p-1)
 return t
def solve(data):
 a=data.split()
 if not a:return b""
 cache={}
 out=[]
 for w in a[1:1+int(a[0])]:
  x=int(w);v=cache.get(x)
  if v is None:v=cache[x]=sig(x)
  out.append(str(v))
 return ("\n".join(out)+"\n").encode()
d="/input"
f=[x for x in os.listdir(d) if x.endswith(".in")] if os.path.isdir(d) else []
if f:
 n=sorted(f)[0];o=os.environ.get("MAKEFUN_OUTPUT_DIR")or"/output";os.makedirs(o,exist_ok=1)
 open(o+"/"+n[:-3]+".out","wb").write(solve(open(d+"/"+n,"rb").read()))
else:sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))
