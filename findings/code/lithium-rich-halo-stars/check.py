# Recounts the numbers in the entry from the two tables. Standard library only.
import csv,os,statistics as s
H=os.path.dirname(os.path.abspath(__file__)); S=[r for r in csv.DictReader(open(H+'/stars.csv')) if 'unclear' not in r['note']]; N=[r for r in csv.DictReader(open(H+'/sodium.csv')) if r['used_in_main_test']=='yes']
print('stars',len(S),'| DESI',sum(r['survey']=='DESI' for r in S),'SDSS',sum(r['survey']=='SDSS' for r in S),'| second telescope',sum(r['second_telescope']=='yes' for r in S),'| giants',sum(r['note']=='giant' for r in S))
print('weakest line in units of its error: %.1f'%min(float(r['lithium_line_A'])/float(r['error_A']) for r in S))
for g,who in((g,w) for w in('doubtful stars left out','all') for g in('first','repeat')):
    d=[float(r['sodium_mA'])-float(r['twins_median_mA']) for r in N if r['group']==g and (who=='all' or r['star_is_unclear']=='no')]; print(who+',',g,'group:',sum(x>0 for x in d),'of',len(d),'above their twins, median extra %.0f mA'%s.median(d))
