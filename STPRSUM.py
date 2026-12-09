import STCORE as c
def show(data):
 points,first,second,sign,label,differences,stats,n,mean,sd,setup,random,normal,confidence,interval,result,inference=data
 test=setup is not None
 mx=sum((x for x,y in points))/n
 my=sum((y for x,y in points))/n
 sx= (sum(((x-mx)**2 for x,y in points))/ (n-1))**0.5
 sy= (sum(((y-my)**2 for x,y in points))/ (n-1))**0.5
 lines=c.summary(['n=%d'%n,'df=%d'% (n-1),'d-bar=%.6g'%mean,'sd=%.6g'%sd,'SE=%.6g'%interval[1],'t*=%.6g'%interval[2],'CI=(%.6g, %.6g)'%interval[3],'C=%.5g%%'% (100*confidence)]+ (['t=%.6g'%result['ts'],'p=%.6g'%inference[0],'alpha=%.5g'%setup['alpha']]if test else []))+ ['d='+label,'PARAMETER mu_d=POPULATION MEAN PAIRED DIFFERENCE.','DEPENDENT MEASUREMENTS; %d INDEPENDENT PAIRS.'%n,'RANDOM PAIRS: '+random,'n=%d; df=n-1=%d'% (n,n-1),'d-bar=%.10g; sd=%.10g'% (mean,sd),'SHAPE CHECK APPLIES TO DIFFERENCES: '+normal,'Q1=%s; MEDIAN=%s; Q3=%s'%tuple((c.exact_text(stats[k])for k in ('Q1','MEDIAN','Q3'))),'LOWER FENCE=%s; UPPER FENCE=%s'% (c.exact_text(stats['LOWER FENCE']),c.exact_text(stats['UPPER FENCE'])),'DIFFERENCE OUTLIERS: '+stats['OUTLIERS'],'NO OUTLIERS ALONE DOES NOT PROVE NORMALITY.','FIRST mean=%.10g; s=%.10g; n=%d'% (mx,sx,n),'SECOND mean=%.10g; s=%.10g; n=%d'% (my,sy,n),'USE SD OF DIFFERENCES; DO NOT TREAT THE TWO LISTS AS INDEPENDENT GROUPS.']
 if test:
  lines+=c.p_words(inference[0],setup['alpha'],setup['alternative'])
 c.view('PAIRED SUMMARY / REQUIREMENTS',lines)
