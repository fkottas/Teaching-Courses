"""Revise selected lecture slides without replacing the approved cover or unrelated OOXML parts.
Run from the course root: python tools/revise_presentations.py
The input is the original repository deck; all new exhibits are editable PowerPoint shapes.
"""
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
from copy import deepcopy
import csv, math, hashlib
from lxml import etree
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.dml.color import RGBColor

ROOT = Path(__file__).resolve().parents[1]
NAVY, TEAL, INK, GRAY = '17324D','087E85','213B50','617386'
WHITE, LIGHT, PALE, COPPER, RED, LINE = 'FFFFFF','F2F5F8','EAF4F5','B9703C','A43B3B','CCD8E1'
GREEN, PINK = 'D5EBE5','F4DEDA'
def rgb(s): return RGBColor.from_string(s)
def rows(week, name):
    with (ROOT/f'lectures/week-{week:02d}/results'/name).open(encoding='utf-8',newline='') as f:
        return list(csv.DictReader(f))

class Slide:
    def __init__(self, p, n, week, section, title, sub, takeaway):
        self.p=p; self.n=n; self.s=p.slides[n-1]
        for sh in list(self.s.shapes):
            e=sh._element; e.getparent().remove(e)
        self.s._element.set('showMasterSp','0')
        self.box(0,0,13.333,7.5,fill=WHITE)
        self.box(0,0,13.333,.12,fill=TEAL)
        self.box(.46,.22,12.4,.28,section,11,TEAL,bold=True)
        self.box(.46,.54,12.4,.60,title,28,NAVY,bold=True)
        self.box(.46,1.18,12.4,.49,sub,15,GRAY)
        self.box(.46,6.65,12.4,.46,takeaway,15,NAVY,fill=PALE,bold=True)
        self.box(.46,7.19,11,.20,f'MACHINE LEARNING IN FINANCE  /  LECTURE {week:02d}',10,GRAY)
        self.box(12.1,7.13,.65,.3,str(n),12,GRAY,align='r')
    def box(self,x,y,w,h,t='',size=18,color=INK,fill=None,bold=False,align='l',font='Aptos',top=False,pad=.07):
        assert x>=0 and y>=0 and x+w<=13.334 and y+h<=7.501,(self.n,x,y,w,h)
        sh=self.s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
        sh.line.fill.background()
        if fill: sh.fill.solid(); sh.fill.fore_color.rgb=rgb(fill)
        else: sh.fill.background()
        tf=sh.text_frame; tf.clear(); tf.word_wrap=True
        tf.margin_left=tf.margin_right=Inches(pad); tf.margin_top=tf.margin_bottom=Inches(.025)
        tf.vertical_anchor=MSO_ANCHOR.TOP if top else MSO_ANCHOR.MIDDLE
        for i,line in enumerate(str(t).split('\n')):
            p=tf.paragraphs[0] if not i else tf.add_paragraph()
            p.alignment={'l':PP_ALIGN.LEFT,'c':PP_ALIGN.CENTER,'r':PP_ALIGN.RIGHT}[align]
            p.space_after=Pt(0); p.space_before=Pt(0)
            r=p.add_run(); r.text=line; r.font.name=font; r.font.size=Pt(size); r.font.bold=bold; r.font.color.rgb=rgb(color)
        return sh
    def table(self, headers, data, widths, x=.55,y=1.86,rowh=.43,size=14,highlights=None):
        for i, row in enumerate([headers]+data):
            xx=x
            for j,(w,val) in enumerate(zip(widths,row)):
                color=WHITE if i==0 else INK
                fill=NAVY if i==0 else (LIGHT if i%2==0 else WHITE)
                if i and highlights and (i-1,j) in highlights: fill=highlights[i-1,j]
                self.box(xx,y+i*rowh,w-.025,rowh-.025,str(val),size,color,fill,bold=i==0,align='l' if j==0 else 'c')
                xx+=w
    def flow(self, items, y=2.2, x=.6, w=12.1, h=1.05):
        bw=(w-(len(items)-1)*.43)/len(items)
        for i,t in enumerate(items):
            xx=x+i*(bw+.43)
            self.box(xx,y,bw,h,t,16,WHITE if i==0 else INK,NAVY if i==0 else PALE,True,'c')
            if i<len(items)-1:self.box(xx+bw,y+.24,.43,.45,'→',22,TEAL,align='c')
    def code_math(self, pairs, note=''):
        self.box(.55,1.82,5.9,.4,'MATHEMATICS',14,WHITE,NAVY,True)
        self.box(6.56,1.82,6.18,.4,'PYTHON  /  SAME OPERATION',14,WHITE,NAVY,True)
        rh=min(.73,3.75/len(pairs))
        for i,(m,c) in enumerate(pairs):
            y=2.27+i*rh
            self.box(.55,y,5.9,rh-.045,m,16,INK,PALE if i%2==0 else LIGHT)
            self.box(6.56,y,6.18,rh-.045,c,13 if len(pairs)>5 else 14,WHITE,NAVY,font='Consolas')
        if note:self.box(.55,6.02,12.18,.50,note,15,GRAY)

def revised(week, name, fn):
    path=ROOT/f'lectures/week-{week:02d}/slides'/name
    p=Presentation(path); assert p.slide_width==12192000 and p.slide_height==6858000
    count=len(p.slides)
    changed=fn(p)
    assert 1 not in changed and len(changed)==len(set(changed))
    # Replace only the named slide XML. Original media, notes, relationships,
    # master, layout, cover, and all other slide parts are copied unchanged.
    replacements={str(p.slides[n-1].part.partname).lstrip('/'):
        etree.tostring(p.slides[n-1]._element,encoding='UTF-8',xml_declaration=True,standalone=True)
        for n in changed}
    with TemporaryDirectory() as td:
        tmp=Path(td)/path.name
        with ZipFile(path) as a, ZipFile(tmp,'w') as b:
            assert set(replacements)<=set(a.namelist())
            original_cover=a.read(str(p.slides[0].part.partname).lstrip('/'))
            for info in a.infolist(): b.writestr(info,replacements.get(info.filename,a.read(info.filename)))
        with ZipFile(path) as a, ZipFile(tmp) as b:
            assert b.testzip() is None
            assert set(a.namelist())==set(b.namelist())
            assert all(a.read(k)==b.read(k) for k in a.namelist() if k not in replacements)
            assert b.read(str(p.slides[0].part.partname).lstrip('/'))==original_cover
        q=Presentation(tmp); assert len(q.slides)==count
        assert all(len(q.slides[n-1].shapes)>8 for n in changed)
        path.write_bytes(tmp.read_bytes())
    print(f'Week {week}: {count} slides; changed {changed}; cover and other package parts unchanged')

def w8(p):
    def s(n,t,sub,take):return Slide(p,n,8,'STACKING' if n<61 else 'CASE-STUDY RESULTS',t,sub,take)
    a=s(59,'A complete stack fit inside one outer split','The outer test rows stay outside every model fit.','Each outer split builds its own meta fit; no test labels enter it.')
    a.box(.55,1.86,8.35,.43,'OUTER TRAINING · 24,000 rows',18,WHITE,NAVY,True)
    a.box(9.1,1.86,3.63,.43,'OUTER TEST · 6,000 rows',17,WHITE,COPPER,True)
    for i in range(3):
        a.box(1.7+i*2.35,2.4,2.2,.36,f'Inner {chr(65+i)}',15,INK,bold=True,align='c')
        a.box(.55,2.83+i*.55,1.1,.45,f'Round {i+1}',14,INK,bold=True)
        for j in range(3):a.box(1.7+j*2.35,2.83+i*.55,2.2,.45,'VALIDATE → OOF' if i==j else 'FIT BASES',15,WHITE if i==j else INK,TEAL if i==j else LIGHT,i==j,'c')
    a.box(.65,4.62,3.8,.85,'24,000 × 4 OOF predictions\nEach row validated once',16,INK,PALE,True,'c')
    a.box(4.5,4.78,.55,.5,'→',25,TEAL,align='c')
    a.box(5.1,4.62,3.6,.85,'Fit meta-logit\nusing training labels only',16,WHITE,NAVY,True,'c')
    a.box(9.13,2.45,3.6,1.18,'Refit all four bases on\n24,000 outer training rows',17,INK,LIGHT,True,'c')
    a.box(9.13,3.72,3.6,.50,'↓',25,TEAL,align='c')
    a.box(9.13,4.35,3.6,1.13,'Score 6,000 rows once\nMeta model → final PD',17,INK,PALE,True,'c')
    a.box(.55,5.85,12.15,.42,'Out-of-fold predictions teach the meta-model without in-sample leakage.',17,GRAY)
    a=s(60,'Cross-fitting: follow the notebook line by line','The inner validation indices are only scored by their corresponding base fits.','Use identical outer splits for every candidate, including the stack.')
    a.box(.55,1.84,7.13,4.5,'for cal, val in inner.split(Xtr, ytr):\n    for j, name in enumerate(BASE):\n        model = clone(candidates[name])\n        model.fit(Xtr[cal], ytr[cal])\n        Z[val, j] = p_event(name, model, Xtr[val])\n\nmeta.fit(Z, ytr)\n# Refit bases on full outer training data.\nstack_p = meta.predict_proba(Z_outer_test)[:, 1]',15,WHITE,NAVY,font='Consolas',top=True,pad=.15)
    for i,t in enumerate(['Reset Z inside each outer split.','Fit on cal; predict only on val.','Train meta-logit on complete OOF Z.','Refit bases; construct Z_outer_test.']):a.box(7.85,1.84+i*1.04,4.88,.89,f'{i+1}  {t}',17,INK,PALE if i==1 else LIGHT,True)
    data=rows(8,'Pairwise_Model_Comparisons.csv')
    models=['Histogram GB','Stack','KNN','RBF SVM approx.','Spline logit','Logit','Linear SVM','Shrinkage LDA','Regularised QDA','Gaussian NB']
    short=['HistGB','Stack','KNN','RBF','Spline','Logit','LinSVM','LDA','QDA','GNB']
    a=s(79,'Which model beats which?','Green = row wins; red = row loses; grey = difference not established.','Holm controls family-wise error for the specified 45 contrasts.')
    wins=0
    for i,model in enumerate(models):
        a.box(2.40+i*.99,1.79,.95,.32,short[i],11,INK,bold=True,align='c')
        a.box(.55,2.15+i*.39,1.8,.36,model,11,INK,bold=True)
        for j,other in enumerate(models):
            mark,fill,fg='—',LIGHT,GRAY
            if i!=j:
                r=next(r for r in data if {r['A'],r['B']}=={model,other})
                if float(r['p_holm'])<=.05:
                    mark='W' if r['superior_on_log_loss']==model else 'L'
                    fill,fg=(GREEN,'116B57') if mark=='W' else (PINK,RED)
                    wins+=int(i<j)
                else:mark,fill='?','E4E9ED'
            a.box(2.40+j*.99,2.15+i*.39,.95,.36,mark,14,fg,fill,True,'c')
    assert wins==38
    a.box(.55,6.16,12.15,.35,'38 of 45 contrasts are statistically significant; this does not prove a commercially useful gain.',15,GRAY)
    a=s(80,'The three closest contrasts, with intervals','Positive comparator-minus-Histogram GB log loss favours Histogram GB.','Statistical significance and practical importance answer different questions.')
    x,w=3.0,8.8
    pos=lambda v:x+w*v/.01
    for i in range(6):
        v=.002*i; a.box(pos(v)-.31,5.57,.62,.35,f'{v:.3f}',12,INK,align='c')
        a.box(pos(v),2.18,.012,3.35,fill=LINE)
    a.box(pos(.002)-.025,2.03,.05,3.50,fill=COPPER)
    a.box(pos(.002)-.66,1.75,1.32,.29,'Margin 0.002',11,COPPER,bold=True,align='c')
    for i,(n,m,l,h) in enumerate([('Stack',.00258,.00071,.00445),('KNN',.00550,.00257,.00842),('RBF SVM',.00636,.00359,.00912)]):
        y=2.67+i*.92; a.box(.55,y-.18,2.3,.55,n,17,INK,bold=True)
        a.box(pos(l),y+.08,pos(h)-pos(l),.08,fill=TEAL)
        for z in [l,h]:a.box(pos(z)-.025,y-.03,.05,.30,fill=TEAL)
        a.box(pos(m)-.08,y-.035,.16,.30,fill=NAVY)
        a.box(9.7,y-.36,3.0,.30,f'[{l:.5f}, {h:.5f}]',12,INK,align='r')
    a.box(.55,6.02,12.15,.44,'Stack: its simultaneous interval excludes zero but includes gains below 0.002.',16,NAVY,bold=True)
    a=s(81,'Histogram GB: statistical and practical gains','Illustrative minimum useful gain: 0.002 log-loss units.','Historical snapshot only; independent future cohorts and economic policy are separate tests.')
    out=[]
    for r in data:
        if 'Histogram GB' not in (r['A'],r['B']):continue
        posi=r['A']=='Histogram GB'; sign=1 if posi else -1
        lo=float(r['low_95_sim']) if posi else -float(r['high_95_sim'])
        hi=float(r['high_95_sim']) if posi else -float(r['low_95_sim'])
        out.append((r['B'] if posi else r['A'],sign*float(r['B_minus_A']),lo,hi,float(r['p_holm'])))
    out.sort(key=lambda r:r[1])
    a.table(['Comparator','Gain','Simultaneous 95% CI','Holm p','Gain > 0.002?'],[[n,f'{m:.5f}',f'{l:.5f} to {h:.5f}',f'{pv:.2e}','Supported' if l>.002 else 'Not established'] for n,m,l,h,pv in out],[3.1,1.55,3.15,1.4,2.75],rowh=.42,size=13,highlights={(i,4):GREEN if r[2]>.002 else 'F7E5D7' for i,r in enumerate(out)})
    a.box(.55,6.18,12.15,.35,'Better log loss does not by itself establish greater lending profit.',15,GRAY)
    return [59,60,79,80,81]

def w9(p):
    def s(n,t,sub,take):return Slide(p,n,9,'02 / WHY NOVEMBER CHANGED' if n<40 else '04 / TESTING THE LENDING RULE',t,sub,take)
    a=s(31,'The utilization counts are what PSI starts with','Compare shares across fixed bins, not counts across samples of different sizes.','The higher-utilization bins grow; PSI measures magnitude, not direction.')
    counts=[[1099,1566,1033,302,0],[1039,2028,2118,815,0],[861,1720,1689,730,0]]
    ns=[4000,6000,5000]; labels=['0–<25%','25–<50%','50–<75%','75–100%','Missing']
    colors=[NAVY,TEAL,COPPER]
    for j,(lab,n) in enumerate(zip(['Dec 22–Mar 23','May–Oct 23','Nov 23–Mar 24'],ns)):a.box(.65+j*4.05,1.78,3.9,.38,f'{lab} · n={n:,}',15,WHITE,colors[j],True,'c')
    for j in range(3):
        for i,lab in enumerate(labels):
            x=.65+j*4.05;y=2.32+i*.72;share=counts[j][i]/ns[j]
            a.box(x,y,1.12,.34,lab,11,INK,bold=True)
            a.box(x+1.15,y+.06,2.00,.24,fill=LIGHT)
            if share:a.box(x+1.15,y+.06,2.00*share/.45,.24,fill=colors[j])
            a.box(x+3.12,y-.04,.80,.35,f'{share:.1%}',11,INK,align='r')
            a.box(x+1.15,y+.32,2.0,.27,f'{counts[j][i]:,} / {ns[j]:,}',10,GRAY)
    a.box(.65,6.06,12.0,.43,'Example: 50–75% utilization increases from 25.8% in the reference to 35.3% in May–October.',15,GRAY)
    a=s(32,'Calculate the same utilization PSI shown in May','Reference: 4,000 applications; May: 1,000. Add 0.5 to each of five counts.','The five unrounded terms sum to 0.1197, the May utilization PSI.')
    old=counts[0]; new=[180,335,336,149,0]; terms=[]
    for i,(x,y) in enumerate(zip(old,new)):
        pp=(x+.5)/4002.5;qq=(y+.5)/1002.5;terms.append((qq-pp)*math.log(qq/pp))
    assert abs(sum(terms)-.11968637950639018)<1e-10
    a.table(['Utilization','Ref. count','May count','Ref. share','May share','PSI term'],[[labels[i],str(old[i]),str(new[i]),f'{(old[i]+.5)/4002.5:.3%}',f'{(new[i]+.5)/1002.5:.3%}',f'{terms[i]:.4f}'] for i in range(5)],[2.5,1.8,1.8,2,2,2],rowh=.62,size=16)
    a.box(.55,5.75,6.05,.60,'Reference total = 4,002.5 after smoothing',16,INK,PALE,True)
    a.box(6.70,5.75,6.05,.60,'May total = 1,002.5 after smoothing',16,INK,LIGHT,True)
    a=s(33,'Compute the first term before adding the other bins','Use proportions, not percentage points, in the logarithm.','Every PSI term is nonnegative; check the underlying shares for direction.')
    a.flow(['Reference share\np = 0.274703','May share\nq = 0.180050','Share difference\nq − p = −0.094653','Log ratio\nln(q/p) ≈ −0.423'],y=2.08)
    a.box(.75,3.42,11.8,.80,'(0.180050 − 0.274703) × ln(0.180050 / 0.274703) ≈ 0.0400',21,WHITE,NAVY,True,'c')
    for i,v in enumerate(terms):
        a.box(.75+i*2.4,4.50,2.25,.78,f'{labels[i]}\n{v:.4f}',16,INK,PALE if i==0 else LIGHT,True,'c')
    a.box(.75,5.55,11.8,.64,f'Sum of unrounded terms = {sum(terms):.4f}',20,TEAL,bold=True,align='c')
    a=s(70,'Adjusted and frozen PD ranking approve the same borrowers','Equal quota: 1,800 of 3,000 eligible applications (60%); realized payoff uses observed outcomes.','At equal volume, value ranking changes selections, not just the probability scale.')
    data=rows(9,'policy_comparison.csv')[:4]
    a.table(['Policy','Approved','Defaults','Bad rate','Approved EAD','Realized net'],[[r['policy'],f"{float(r['approved']):,.0f}",f"{float(r['bad']):,.0f}",f"{float(r['bad_rate']):.2%}",f"€{float(r['ead'])/1e6:.2f}m",f"€{float(r['real_net'])/1000:+.1f}k"] for r in data],[3.0,1.55,1.5,1.7,2.0,2.4],rowh=.52,size=14)
    base,val=data[0],data[3]
    bnet=float(base['real_net']);gain=float(val['real_gain'])-float(base['real_gain']);loss=float(base['real_loss'])-float(val['real_loss']);vnet=float(val['real_net'])
    assert abs(bnet+gain+loss-vnet)<.01
    a.flow([f'Frozen PD net\n€{bnet/1000:+.1f}k',f'Repayment gains\n€{gain/1000:+.1f}k',f'Lower default losses\n€{loss/1000:+.1f}k',f'Value rule net\n€{vnet/1000:+.1f}k'],y=4.65,h=1.12)
    a.box(.55,6.01,12.15,.4,'Both rules approve 60%; the value rule earns more despite a slightly higher bad rate.',15,GRAY)
    a=s(80,'What severity would turn the value rule’s net to zero?','Hold the same 1,800 approvals and outcomes fixed; only default loss severity changes.','A 10% loss increase crosses the break-even point: the profit is not robust to this stress.')
    G=float(val['real_gain']);L=float(val['real_loss']);m=G/L
    a.box(.55,1.86,12.15,.55,f'Break-even multiplier = G / L = €{G:,.2f} / €{L:,.2f} = {m:.3f}',19,WHITE,NAVY,True,'c')
    x0,w,y0=4.2,7.65,4.13; scale=150000
    a.box(x0,y0,.025,1.75,fill=GRAY)
    for i,stress in enumerate([0,.05,.10,.15]):
        net=G-(1+stress)*L;y=2.67+i*.70
        a.box(.65,y,2.8,.48,f'Loss +{stress:.0%}',16,INK,bold=True)
        a.box(3.55,y,.04,.48,fill=LINE)
        bw=abs(net)/scale*3.0
        a.box(6.7 if net>=0 else 6.7-bw,y+.08,max(.025,bw),.30,fill=TEAL if net>=0 else RED)
        a.box(9.9,y,2.7,.48,f'€{net/1000:+.1f}k',17,INK,bold=True,align='r')
    a.box(6.7,2.60,.025,2.8,fill=GRAY)
    a.box(.55,5.73,12.15,.62,f'Break-even loss increase: {(m-1):.1%}. At +10%, net is €{(G-1.10*L)/3000:+.2f} per eligible applicant.',17,INK,PALE,True)
    return [31,32,33,70,80]

def w12(p):
    def s(n,t,sub,take):return Slide(p,n,12,'04 / BACKPROPAGATION' if n<55 else '05 / FROM ONE UPDATE TO A FITTED MODEL',t,sub,take)
    a=s(35,'Backpropagation starts at the loss','Read the forward values left to right and the derivative path right to left.','Keep the old weights and cached forward values until the gradient is complete.')
    a.flow(['Hidden scores\nz = [0.20, 0.40]','ReLU output\nh = [0.20, 0.40]','Output logit\ns = −1.04','Sigmoid\np = 0.26115','Loss\nL = 1.34266'],y=2.15,h=1.15)
    a.box(.65,3.62,12.05,.58,'←  ∂L/∂z  ←  ∂L/∂h  ←  ∂L/∂s  ←  ∂L/∂p  ←  1',23,RED,bold=True,align='c')
    a.box(.65,4.51,5.9,1.25,'Forward propagation\nCompute and cache the values.',19,INK,LIGHT,True)
    a.box(6.75,4.51,5.95,1.25,'Backpropagation\nMultiply local slopes; add at shared paths.',19,INK,PALE,True)
    a=s(36,'The chain rule: follow a small change','Raise w₁₁ by 0.01; freeze every other parameter.','Multiply slopes along a single path; a finite difference is an independent check.')
    a.flow(['Δw₁₁ = +0.01','Δz₁ = 0.60 × 0.01\n= +0.006','Δh₁ = +0.006\nReLU slope = 1','Δs = 1.20 × 0.006\n= +0.0072','ΔL ≈ −0.73885 × 0.0072\n= −0.00532'],y=2.15,h=1.34)
    a.box(.65,4.05,12.05,.75,'∂L/∂w₁₁ = (∂L/∂s) × v₁ × ReLU′(z₁) × x₁',22,WHITE,NAVY,True,'c')
    a.box(.65,5.10,12.05,.65,'Fresh forward pass: exact finite change ≈ −0.005315; linear approximation ≈ −0.00532.',18,INK,PALE,True)
    a=s(44,'Trace the loss to hidden neuron 1','Use the old output weight v₁ = +1.20 and original z₁ = +0.20.','The optimizer has not run yet; use the weights that made the original prediction.')
    a.flow(['Loss slope\n∂L/∂s = −0.738850','Output weight\nv₁ = +1.20','ReLU slope\n1[z₁ > 0] = 1','Hidden slope\nδ₁ = −0.886620'],y=2.35,h=1.28)
    a.box(.65,4.04,12.05,.82,'δ₁ = −0.738850 × 1.20 × 1 = −0.886620',23,WHITE,NAVY,True,'c')
    a.box(.65,5.16,12.05,.65,'δ₁ is ∂L/∂z₁: increasing the raw hidden score reduces the loss locally for this borrower.',17,INK,PALE)
    a=s(48,'When paths meet, add their contributions','Changing x₁ affects both hidden neurons, so both paths reach the loss.','Multiply within a path; sum across paths. Inputs are not optimizer parameters.')
    a.box(.65,3.18,2.2,.95,'Input x₁\n0.60',19,WHITE,NAVY,True,'c')
    for i,(t,v) in enumerate([('Neuron 1: δ₁ × w₁₁','−0.886620 × 1.00'),('Neuron 2: δ₂ × w₂₁','+0.517195 × 0.50')]):
        y=2.25+i*1.82;a.box(3.05,y+.25,.55,.5,'→',23,TEAL,align='c');a.box(3.7,y,5.1,1.10,t+'\n'+v,18,INK,PALE,True,'c');a.box(8.9,y+.25,.55,.5,'→',23,TEAL,align='c')
    a.box(9.55,3.18,3.10,.95,'Sum\n−0.628023',20,WHITE,NAVY,True,'c')
    a.box(.65,5.64,12.05,.57,'The sum uses unrounded slopes. x₁ is a measured borrower feature, not a trainable weight.',16,GRAY)
    a=s(49,'Check one backpropagated gradient independently','Nudge only w₁₁; recompute the original loss at both points.','Numerical checks validate derivatives; backpropagation is the scalable calculation.')
    a.table(['Trial w₁₁','Loss','Other parameters'],[['0.999900','1.3427135451','Unchanged'],['1.000100','1.3426071507','Unchanged']],[3.2,4.4,4.6],rowh=.65,size=18)
    a.box(.65,4.15,12.05,.85,'[1.3426071507 − 1.3427135451] / 0.000200 ≈ −0.531972',22,WHITE,NAVY,True,'c')
    a.box(.65,5.25,12.05,.70,'Backpropagation gives −0.531972 as well. Check all nine parameters in training_step.py.',18,INK,PALE,True)
    a=s(59,'Write the same forward pass in Python','The original borrower and all nine weights stay unchanged.','The logit-based loss is mathematically equal to binary cross-entropy and stable numerically.')
    a.code_math([('Import and initialize','import numpy as np\nfrom scipy.special import expit'),('x = [0.60, 0.30]; y = 1','x, y = np.array([.60, .30]), 1'),('W = [[1, −1], [0.5, 1]]','W = np.array([[1., -1.], [.50, 1.]])'),('z = Wx + b; h = max(0,z)','z = W @ x + [-.10, -.20]\nh = np.maximum(0., z)'),('s = vᵀh + c','s = np.array([1.20, -.70]) @ h - 1.'),('p = sigmoid(s); L = softplus(s) − ys','p = expit(s)\nL = np.logaddexp(0., s) - y*s')],'h = [0.20, 0.40]; s = −1.04; p = 0.261150; L = 1.342660.')
    a=s(60,'Write the backward pass in Python','Use the old cached forward values; no parameter update yet.','The optimizer separately applies θ ← θ − 0.10 × grad.')
    a.code_math([('δs = p − y','ds = p - y'),('∂L/∂v = δs h; ∂L/∂c = δs','v = np.array([1.20, -.70])\ndv, dc = ds * h, ds'),('δz = δs v ⊙ 1[z > 0]','dz = ds * v * (z > 0)'),('∂L/∂W = δz xᵀ; ∂L/∂b = δz','dW = np.outer(dz, x)\ndb = dz'),('Assemble nine derivatives','grad = np.r_[dW.ravel(), db, dv, dc]')],'ds = −0.738850; dz = [−0.886620, +0.517195]; gradient length = 9.')
    a=s(61,'Match the four training operations to PyTorch','The network returns raw logits; SGD uses learning rate 0.10.','Backward computes derivatives; step changes the parameters; zero_grad clears previous gradients.')
    a.code_math([('Reset gradients from the previous batch','optimizer.zero_grad()'),('Compute the batch logits','s = net(x_batch).squeeze(-1)'),('L = mean binary cross-entropy','loss = loss_fn(s, y_batch)'),('Compute ∇θ L','loss.backward()'),('θ ← θ − 0.10 ∇θ L','optimizer.step()')],'loss_fn = torch.nn.BCEWithLogitsLoss(); manual and autograd gradients agree on all nine parameters.')
    a=s(62,'Keep the training loss on the correct scale','BCEWithLogitsLoss already combines sigmoid with binary cross-entropy.','Use sigmoid at scoring time for probabilities; feed raw logits to this loss.')
    a.table(['Input','Internal probability','Loss on y=1'],[['Raw logit s = −1.04','sigmoid(−1.04) = 0.26115','1.342660'],['Probability p = 0.26115','sigmoid(0.26115) ≈ 0.56492','0.571073 (wrong)']],[4.0,5.0,3.2],rowh=.76,size=17,highlights={(0,2):GREEN,(1,2):PINK})
    a.box(.65,4.55,12.05,.9,'L(s,y) = log(1 + exp(s)) − ys',23,WHITE,NAVY,True,'c')
    a.box(.65,5.65,12.05,.62,'A smaller loss is not better when computed from the wrong probability.',18,INK,PALE,True)
    return [35,36,44,48,49,59,60,61,62]

if __name__=='__main__':
    revised(8,'Lecture_08_Classification_Models_and_Statistical_Comparison_2026-2027.pptx',w8)
    revised(9,'Lecture_09_Machine_Learning_and_Financial_Performance_2026-2027.pptx',w9)
    revised(12,'Lecture_12_Neural_Networks_for_Financial_Prediction.pptx',w12)
