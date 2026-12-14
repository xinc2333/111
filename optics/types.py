from engine.design import *
bone=(.982,.927,.822);black=(.056,.048,.042);hot=(1.28,.316,.086)
vermilion=(.844,.201,.045)
def move(a):
 t=a.t;v=ease(21.195,21.52,t)
 if t<21.2:
  b=ease(19.758,19.97,t)*(1-ease(20.4,20.48,t))
  a.text(shots[10]['title'],91,300,60,bone,'display',alpha=b)
  a.text('2016.03.10',96,209,26,hot,'mono',alpha=b,track=3.5)
  a.text('第二局',96,382,33,bone,'sc',alpha=b,track=5)
  b=ease(20.42,20.52,t)*(1-ease(20.88,21.09,t))
  a.text('第',99,219,49,bone,'sc',alpha=b)
  a.text('37',82,408,280,bone,'en',alpha=b,track=-13)
  a.text('手',436,514,50,bone,'sc',alpha=b)
  a.text('五路肩冲',106,631,39,hot,'display',alpha=b,track=9)
  a.text('objective: win',97,991,20,hot,'mono',alpha=b+.4,track=1.4)
  return
 x=1131.72;y=523.8;gap=48.315
 j,k=np.meshgrid(np.arange(-9,10),np.arange(-9,10))
 w='The dominant sequence transduction models are based on complex recurrent or convolutional neural networks that include an encoder'.split()
 j=j.flatten();k=k.flatten()
 p=vec(j*gap+x,k*gap+y)
 de=ease(21.195,21.58,t)
 r=rx(-.38*ease(22.22,22.63,t))
 cen=vec(x,y)
 p=(p-cen)@r.T+cen
 for pts in [p,p.reshape(19,19,3).transpose(1,0,2).reshape(-1,3)]:
  a.lines(pts[::19],pts[18::19],black,1.1,.52)
 m=.1+.77*np.maximum(0,np.sin(j*k*3.7+j*.78-t*2.2))**6
 m[abs(j-k)<=0]=.99
 a.many(p,r[:,0]*42,r[:,1]*42,np.where((j==k)[:,None],vermilion,black),m*v)
 for i,word in enumerate(w):
  a.text(word,x+9*gap+41,y+(i-9)*gap,20,black,'en',alpha=v)
  a.text(word,x+(i-9)*gap,1000,14,black,"en",.5,v,rot=rz(-.65))
 for i in range(37):
  if i==36 or i%4==0:
   g=np.linspace(0,1,59)[:,None];f=ease(.022*i,.22+.022*i,t-21.195)
   l=p[(61*i)%361];e=p[(i*97+163)%361]
   a.path(l+(e-l)*g*f+vec(0,-56,434)*4*g*f*(1-g*f),vermilion,1.93,.91)
 a.text('2017',89,187,39,vermilion,'mono',alpha=v,track=4)
 a.text("Transformer",86,321,91,black,"display",alpha=v,track=-2,mw=545)
 a.line(91,423,601,423,black,1.6,v)
 a.text('自注意力机制',96,512,41,black,'sc',alpha=v,track=5)
def lettering(a,k):
 if k==2:move(a)
 if k==3:
  t=a.t;u=t-52.453
  p=a.model.project((0,1.32,1.231));x,y=p;w=a.model.project((.85,1.32,1.231))[0]-x
  a.text('CAFÉ',x,y,.23*w,bone,'mb',.5,track=w*.08,rot=rz(.073))
  for j in range(5):
   b=np.linspace(0,1,50)[:,None];start=np.array(a.model.project(a.model.loc[j+5]))
   tip=np.array(a.model.project(a.model.loc[j]))
   path=start+(tip-start)*b-4*b*(1-b)*np.array([0,144+j*13])
   f=ease(j*.08,j*.08+.76,u);g=ease(1.31,2.26,u)
   q=path[int(g*49):int(f*49)+1]
   if len(q)>1:
    a.path(vec(*q.T),hot,1.8,.87)
    a.disc(*q[-1],5,hot)
  f=ease(.03,.32,u)*(1-ease(2.18,2.71,u))
  a.text('2023.04.07',94,126,27,hot,'mono',alpha=f,track=4)
  a.text('斯坦福',90,248,102,bone,'display',alpha=f)
  a.text('AI 小镇',89,376,106,bone,'display',alpha=f)
  a.text('25 个智能体自发筹办派对',96,495,32,bone,'sc',alpha=f)
  a.text('记忆　检索　反思　计划',96,549,24,bone,'sc',alpha=f)
  a.text('objective: daily life',1821,90,23,hot,'mono',1)
  a.text('12 人受邀，5 人赴约',98,234,58,bone,'display',alpha=ease(2.65,2.81,u))
 if k==4:
  d=a.d
  f=ease(0,.18,d)*(1-ease(1.82,2.81,d))
  a.text("人类写下的",84,301,136,bone,'display',alpha=f,track=-5,limit=1+int(d*7))
  a.text("一切",76,568,298,hot,'display',alpha=f*ease(.57,.81,d),track=-18)
  a.text("网页　对话　代码　论文　书籍",99,816,26,bone,'sc',alpha=f,track=4)
  a.text("2023.12",96,143,25,bone,'mono',alpha=f,track=4)

 if k==5:
  d=a.t-219.518
  if a.s==78:
   a.text('黎曼猜想',92,228,94,bone,'display',alpha=ease(0,.2,d))
   for j,z in enumerate(['14.134725…','21.022040…','25.010858…']):
    a.text(z,96,345+j*65,41,hot,'mono',alpha=ease(j*.24,.16+j*.24,d))
  else:
   f=ease(1.42,1.77,d)*(1-ease(4.75,5.39,d))
   a.text("2026.11.20",97,128,29,hot,'mono',alpha=f,track=3)
   a.text("广义黎曼",89,249,119,bone,'display',alpha=f)
   a.text("猜想",86,401,132,bone,'display',alpha=f)
   a.text("Lean 4 证明",94,557,74,hot,'display',alpha=f)
   for j,line in enumerate(a.row['caption'].splitlines()):
    a.text(line,97,683+j*47,29,bone,'sc',alpha=f*ease(1.78+j*.15,2.18+j*.15,d))
   a.image('claude',379,128,36,36,hot,f)
 if k==6:
  t=a.t
  a.glow=.16
  if t>265.45:
   count=max(0,min(10,1+int((t-266.224)/.137))) if t>=266.224 else 0
   a.text('objective:',781,930,54,bone,'mono',limit=count,track=2.5)
   a.rect(788+32.2*count,935,14,56,hot,ease(265.45,266.12,t)*(1 if count<10 or (t-267.612)%.71856<.447 else .015))
