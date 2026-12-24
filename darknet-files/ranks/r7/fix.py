import sys;sys.path.insert(0,'t')
from fixlib import Fix
F=Fix('r7')
F.t("That is tonight's file. One bank chief. One plea. One unforgettable number. Open with the end, then rewind to how Oceanic rose,","That is tonight's file. One bank chief. One plea. One unforgettable number. How Oceanic rose,")
F.t('how a courtroom bargain turned','and how a courtroom bargain turned') if False else None
F.t('First, be precise about what she admitted, because precision is respect for depositors and fairness to her.','First, what exactly did she admit? Being precise is respect for depositors, and fairness to her.')
F.t('A documentary that turns her into a cartoon villain misses the lesson.','Turning her into a cartoon villain misses the lesson.')
F.t('That is a case summary allegation and finding, and we label it as that source. It is a serious claim.','That is what the case summary says, and it is a serious claim.')
F.t('at different stages. Use the settled public record carefully. She faced','at different stages. She faced')
F.t('We present that as reported, with the court order as quoted. A poor','That is what was reported. A poor')
F.t('In 2015, reporting said a Senate','In 2015, she went to court herself, seeking to regain assets, and AMCON asked the judge to throw the case out. That same year, reporting said a Senate')
F.t('Claims, investigated, not a conviction in that report. We label them as claims.','Those were claims under investigation, not a conviction.')
F.t('Again, allegation in a case study, not our verdict.','Again, that is an allegation.')
F.t('Pause here and explain connected lending in plain language, because without it the numbers float past you. Imagine','So what is connected lending, in plain language? Imagine')
F.t('AMCON deserves a minute too, because viewers hear the name and switch off. The Asset','And AMCON? The Asset')
for c in F.D['ch']:
    for p in list(c['p']):
        if p.startswith('So judge Cecilia Ibru'):c['p'].remove(p);J=[p]
        elif p.startswith('That is a more useful lesson'):c['p'].remove(p);J+=[p]
L=F.D['ch'][-1]['p'];i=[k for k,p in enumerate(L) if p.startswith('If this Nigerian money')][0];L[i:i]=J
F.t('If this Nigerian money story held you, watch our Abacha film next.','Watch our Abacha film next.')
F.t('is years of administration nobody films.','is years of administration nobody sees.')
F.reel(5,'Connected lending is simple.','Connected lending is simple to explain.')
F.save()
