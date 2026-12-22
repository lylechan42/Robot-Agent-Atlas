"""Recalculate aggregate errors and within-task ordering from Demo2Eval v1 Table IV.
Source https://arxiv.org/html/2612.33436v1#S4.T4
The physical percentages are rounded to one decimal place, with 30 trials per cell.
Compare the printed table with rates reconstructed from integer counts. No individual trials are available.
"""
from math import sqrt
from statistics import mean

tasks = ("block", "bottle", "conveyor", "alarm", "coin")
real = [70.0,86.7,50.0,20.0,26.7,10.0,23.3,50.0,20.0,6.7]
sync = [62,70,37,25,9,3,37,68,9,11]
async_rates = [60,65,33,22,25,0,33,54,10,7]
target = [round(x*30/100)*100/30 for x in real]
assert [round(x,1) for x in target] == real

def ranks(a):
    return [1+sum(y<x for y in a)+(a.count(x)-1)/2 for x in a]

def corr(x,y):
    a,b = mean(x),mean(y)
    return sum((i-a)*(j-b) for i,j in zip(x,y))/sqrt(sum((i-a)**2 for i in x)*sum((i-b)**2 for i in y))

def errors(x):
    return [abs(i-j) for i,j in zip(x,target)]

if __name__=='__main__':
    exact=target
    target=real
    print('Printed percentages')
    for label,x in [('sync',sync),('async',async_rates)]:
        print(label,round(mean(errors(x)),2),round(corr(x,target),3),round(corr(ranks(x),ranks(target)),3))
    target=exact
    print('Integer counts')
    print('mode\tMAE_pp\tPearson\tSpearman\tcorrect_order_out_of_5')
    for name,x in [('sync',sync),('async',async_rates)]:
        matched=sum((x[i]-x[i+1])*(target[i]-target[i+1])>0 for i in range(0,10,2))
        print(name,round(mean(errors(x)),3),round(corr(x,target),3),round(corr(ranks(x),ranks(target)),3),matched,sep='\t')
    print('task\tpolicy\treal_count_out_of_30\tsync_error_pp\tasync_error_pp\tchange_pp')
    for i,(a,b) in enumerate(zip(errors(sync),errors(async_rates))):
        print(tasks[i//2],('pi0.5','XR1')[i%2],round(target[i]*.3),round(a,2),round(b,2),round(b-a,2),sep='\t')
