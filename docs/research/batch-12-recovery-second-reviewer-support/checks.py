"""Published Table 11/12 scalar transcriptions and synthetic algebra checks.
No model or model weights are loaded or evaluated. Python standard library only.
"""
import csv, math, pathlib, statistics
D=pathlib.Path(__file__).parent
qwen=[(6.14,.0082,.724),(6.06,.0083,.718),(5.91,.0106,.717),(5.84,.0110,.720),(5.16,.0135,.728),(5.11,.0140,.719),(5.26,.0140,.727),(5.02,.0196,.717),(4.93,.0208,.722),(4.34,.0285,.725),(4.16,.0334,.726),(4.06,.0335,.717),(4.09,.0336,.724),(3.89,.0434,.715),(3.99,.0451,.707),(4.15,.0504,.731),(4.22,.0582,.723),(3.93,.0689,.721),(3.15,.0842,.708),(3.13,.0850,.705),(3.80,.0944,.714),(3.39,.0985,.705),(3.30,.0994,.695),(3.48,.1223,.706),(3.00,.1273,.706),(2.71,.1917,.685),(2.69,.2092,.674),(2.17,.2733,.654)]
dev=[(8.50,.0008,.696),(9.84,.0009,.700),(7.05,.0019,.694),(6.67,.0025,.695),(6.56,.0027,.711),(6.56,.0027,.697),(5.83,.0069,.699),(5.69,.0070,.690),(5.69,.0071,.692),(5.69,.0072,.692),(5.53,.0084,.695),(5.53,.0086,.695),(4.92,.0200,.695),(4.86,.0219,.694),(4.86,.0222,.696),(5.04,.0266,.697),(4.60,.0274,.691),(4.57,.0278,.685),(4.57,.0279,.696),(4.33,.0284,.691),(4.33,.0286,.697),(4.58,.0387,.690),(4.04,.0473,.698),(4.02,.0600,.691),(3.89,.0684,.683),(3.47,.1181,.685),(3.53,.1260,.663),(3.19,.2062,.672),(3.15,.2579,.636),(3.19,.2592,.655),(2.96,.2733,.658),(3.07,.2913,.635),(3.01,.2936,.631),(2.78,.3617,.639),(2.67,.4425,.620),(2.79,.5013,.613),(2.43,.6525,.572),(2.34,.7991,.536),(2.29,1.2795,.348),(2.04,2.7823,.128),(1.88,3.5199,.089)]
def ranks(xs):
    return [sum(y<x for y in xs)+(sum(y==x for y in xs)+1)/2 for x in xs]
def rho(rows):
    return statistics.correlation(ranks([r[1] for r in rows]),ranks([r[2] for r in rows]))
with (D/'s191_table11_12_transcribed.csv').open('w') as f:
    w=csv.writer(f); w.writerow(['cohort','row_order','bpw','KLD','composite','zone'])
    for name,rows,n in [('Qwen',qwen,17),('Devstral',dev,16)]:
        for i,r in enumerate(rows): w.writerow([name,i+1,*r,'silent' if i<n else 'lossy'])
        print(name,'n',len(rows),'rho overall',round(rho(rows),5),'silent',n,round(rho(rows[:n]),5),'lossy',round(rho(rows[n:]),5))
        lo=rows[:n]; hi=rows[n:]
        print('silent score range',min(r[2] for r in lo),max(r[2] for r in lo),'KLD range',lo[0][1],lo[-1][1])
        print('lossy score range',min(r[2] for r in hi),max(r[2] for r in hi))
        # Direction of improvement if only choosing smallest KLD, within silent zone.
        best=max(r[2] for r in lo); print('lowest KL score',lo[0][2],'max',best,'gap pp',round(100*(best-lo[0][2]),4))
for label,start,end in [('STE',3.1721,3.1644),('1e-5',3.1951,3.0800),('1e-4',3.1950,3.0241),('1e-3',3.1951,3.0913),('1e-1',3.1950,7.1105)]:
    print('S34',label,'delta',round(end-start,4),'ppl ratio',round(math.exp(end-start),5))
print('S34 final ratio',math.exp(3.0241-3.1644),'difference-in-differences',(3.0241-3.1950)-(3.1644-3.1721))
x=[1,1,1,1]; k=1; threshold=sorted(x,reverse=True)[k-1]; assert sum(v>=threshold for v in x)==4; print('threshold tie quota',k,'actual',sum(v>=threshold for v in x))
z=[1,-1,-2,2]; c=[1,.5,.25]
lhs=sum(c[t-1]*(z[t]-z[t-1]) for t in range(1,len(z)))
rhs=c[-1]*z[-1]-c[0]*z[0]+sum((c[t-1]-c[t])*z[t] for t in range(1,len(z)-1))
assert abs(lhs-rhs)<1e-12; print('feedback identity',lhs,rhs,'naive endpoint diff',z[-1]-z[0])
print('LFM3 lengths',[(b-a)/a*100 for a,b in zip([8.2,7.4,9.6],[7.4,9.6,9.9])])
print('FPT kurtosis reduction',100*(2278-544)/2278)
bolt=[55.60,71.21,79.12,38.15,82.84,67.31,60.50,74.13,52.32,82.40,22.95,79.99,64.00,45.26,85.76,69.92,48.67,67.22,40.73,77.88,69.29]
vanilla=[51.12,65.21,80.36,37.42,81.29,64.32,58.06,70.23,46.95,83.50,24.33,78.44,59.79,42.69,82.92,64.30,44.37,66.55,38.85,76.92,63.50]
xs=[51.91,69.07,78.79,38.19,81.30,65.95,60.67,70.44,42.05,83.19,25.32,81.40,59.00,44.47,85.84,70.20,47.33,68.04,38.74,77.06,64.11]
nl=[52.12,69.86,75.65,38.28,82.04,67.68,60.92,69.88,48.74,83.65,25.46,81.25,63.33,43.08,86.88,72.80,47.67,66.68,39.95,78.24,66.31]
print('Bolt E4B Q4 means',*[round(statistics.mean(a),5) for a in [bolt,vanilla,xs,nl]])
print('Bolt Q4 imatrix vs vanilla avg delta',statistics.mean(bolt)-statistics.mean(vanilla),'wins',sum(a>b for a,b in zip(bolt,vanilla)))
print('S51 union flip counts average',sum(i*p for i,p in enumerate([84,7.7,4.2,2.5,1.1,.3,0]))/100)
