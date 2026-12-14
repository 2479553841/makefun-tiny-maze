import os
i=os.getenv("MAKEFUN_INPUT_DIR");n=os.listdir(i)[0];t=open(i+'/'+n).read().split()[::-1];w=open(os.getenv("MAKEFUN_OUTPUT_DIR")+'/'+n[:-2]+'out', 'w');g=lambda: int(t.pop());g()
while t:
  r=g();c=1+g();m='#'.join(t.pop() for _ in range(r));o={i for i, a in enumerate(m)if a>'#'};f={m.find("S")};e=m.find("E");d=0
  while e not in f and f:f={p+q for p in f for q in (1, -1, c, -c)}&o;o-=f;d+=1
  print(d if e in f else -1, file=w)