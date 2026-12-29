"""Python 3. Vertical no-drag comparison only. Source: NAR Estes A8, p.2
https://www.thrustcurve.org/motors/cert/62e1472fd917b20004b6c82c/A8.pdf
Motor mass is the data-file header, not the measured mass of a flown motor.
"""
import csv
# Seconds, newtons. Linear interpolation from zero thrust at ignition.
curve=[(0,0),(.041,.512),(.084,2.115),(.127,4.358),(.166,6.794),(.192,8.588),(.206,9.294),(.226,9.730),(.236,8.845),(.247,7.179),(.261,5.063),(.277,3.717),(.306,3.205),(.351,2.884),(.405,2.499),(.467,2.371),(.532,2.307),(.589,2.371),(.632,2.371),(.652,2.243),(.668,1.794),(.684,1.153),(.703,.448),(.73,0)]
g=9.81
impulse=sum((t1-t0)*(f0+f1)/2 for (t0,f0),(t1,f1) in zip(curve,curve[1:]))
def model(dry_g,n):
    dt=.73/n
    j=1
    v=h=used=0
    for k in range(n):
        t=(k+.5)*dt
        while t>curve[j][0]:
            j+=1
        a,x=curve[j-1]
        b,y=curve[j]
        force=x+(y-x)*(t-a)/(b-a)
        fraction=(used+.5*force*dt)/impulse
        kg=(dry_g+16.35-3.3*fraction)/1000
        new_v=max(0,v+(force/kg-g)*dt)
        h+=(new_v+v)*.5*dt
        v=new_v
        used+=force*dt
    assert abs(used-impulse)<1e-8
    coast=v*v/(2*g)
    return [dry_g,dry_g+16.35,impulse,v,h,coast,h+coast,(h+coast)/.3048]
if __name__=='__main__':
    with open('model.csv','w',newline='') as f:
        w=csv.writer(f)
        w.writerow('scenario no_motor_g initial_g impulse_Ns burnout_m_s powered_m coast_m peak_m peak_ft'.split())
        for name,dry in [('stock_reference',34),('log01_mass_assumption',48)]:
            r=model(dry,7300)
            assert abs(r[-1]-model(dry,14600)[-1])<.001
            w.writerow([name]+[round(x,6) for x in r])
