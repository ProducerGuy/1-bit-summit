# Independent arithmetic only; no ML libraries or inference.
n=m=4096; c=410; k=128; g=m//k
rc=2*n*c+16*(2*n*g+2*c)+n*(m-c)+32*(n*g+m-c)+n*m+m
cgb=rc+16*(2*n*g+2*c)
print('ARB-RC bpw:',rc/(n*m),'CGB bpw:',cgb/(n*m))
print('theoretical operation ratio:',1/(128*(1/(4096*15)+1/(128*2048))))
print('ThakiCloud ratio:',4.213/2.027)
print('F11 reciprocal mean PPL ratio:',100/2.0855)
print('27B payload-replacement PPL ratio:',23606/18.5851)
print('Noda PPL:',9.56*11.951)
print('Bolt GPQA and IFBench retention:',100*86.43/88.83,100*66.17/68.71)
