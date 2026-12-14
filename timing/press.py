from atelier.film import *
from .score import *
from .dial import dial
from bisect import bisect_right
EDITS={s:joins[s] for s in (3,4,5,6,7,8,9,10,11,15,32,69,70,71,72,78,83,84,88,89) if s in joins}
HIDE=set(r['date'] for r in shots if r['date'])|{q[4] for q in quotes[2:]}|{q[6] for q in quotes[2:]}
EDITS[28]=(2,12,.631,.476)
EDITS[82]=(3,9,.504,.451)
EDITS[88]=(6,7,.59,.432)
EDITS[34]=(5,10,.64,.569)
EDITS.update({58:(1,11,.677,.431),59:(1,8,.676,.427),60:(3,9,.66,.42),64:(4,10,.769,.494),65:(4,8,.689,.434),66:(5,10,.653,.42)})
class Camera(Press):
    def __init__(self,w,deep=False):
        super().__init__(w,deep)
        fs=src('print.frag').replace('uniform vec4 expo;', '''uniform vec4 expo;
        uniform float warm;''').replace('c*=1.022', '''float lum=dot(c,vec3(.27,.64,.09));
        float weight=clamp((max(c.b,c.g)-c.r)*6.+(c.b-c.g)*3.,0.,1.);
        vec3 brass=vec3(1.155,.926,.729)*lum+vec3(.159,.041,.0)*min(1.,2.23*lum);
        if(expo.x>67.50 && expo.x<68.80){
            // Preserve speculars on the wet street but expose its neon in copper and gold.
            float pink=smoothstep(.01,.136,c.b-c.g);
            float cool=smoothstep(.0,.14,c.b-c.r);
            float value=dot(c,vec3(.29,.52,.19));
            vec3 gold=vec3(1.24,.943,.718)*value;
            gold+=vec3(.20,.054,.016)*min(1.,1.8*value);
            c=mix(c,gold,max(pink,cool));
        }
        c=mix(c,brass,weight*warm);
        c*=1.022''')
        if not getattr(self,'short_neon',True):
            fs=fs.replace('if(expo.x>67.50 && expo.x<68.80)', 'if(false)')
        self.dev=self.ctx.vertex_array(self.ctx.program(vertex_shader=vs,fragment_shader=fs),[])
        self.dev.program['verse']=1
    def finish(self):
        if 89<=self.s<=91:
            from .returning import witness
            witness(self)
        if self.s==61:
            # Raise the inner rim before the paper shot. Ease the luminance jump over 8 frames.
            if self.t<149.12:
                self.flash+=.53*ease(148.461,149.091,self.t)
            else:self.fade=.82+.18*ease(149.12,149.72,self.t)
        if self.s==82:self.fade=1.
        if self.s==80:
            b=ease(.54,.803,self.u)
            self.text('观测舱',93,712,76,P,'display',alpha=b,track=5.6)
            self.text('1950   —   2026',100,826,33,A,'mono',alpha=b,track=2.4)
            for j in [-1,1]:
                x=959+j*(167+293*ease(.773,1,self.u))
                r=ry(j*(1.-self.u)*2.398)@rz(j*.061)
                poly(self,vec(x,496,0),256,273,r,brass,b*.65,1.44)
                self.text('VP' if j<0 else 'VNP',x,493,53,P,'en',.5,ease(.831,.97,self.u))
        if self.s==59:
            self.text('东京街头，入夜后下起雨。',739,824,37,P,'sc',alpha=ease(0,.176,self.u),track=1.6)
        if self.s==72:
            from .relay import sunrise
            sunrise(self)
        super().finish()
    @lru_cache(None)
    def pic(self,n):
        if n=='recall' and (ROOT/'negative.jpg').exists():
            im=Image.open(ROOT/'negative.jpg').convert('RGBA')
            tex=self.ctx.texture(im.size,4,im.tobytes());tex.build_mipmaps()
            tex.repeat_x=tex.repeat_y=False
            return tex
        return super().pic(n)
    def rect(self,x,y,w,h,*args,**kw):
        if getattr(self,'s',0) in (90,91) and y==935 and w==14:return
        if getattr(self,'s',0)==59 and y==825:return
        return super().rect(x,y,w,h,*args,**kw)
    in_caption=False
    def text(self,txt,x,y,*args,**kw):
        if not self.in_caption:
            if txt in HIDE and not (self.s==5 and x>600):return 0
            if self.s<=2 and len(args)>4 and txt in (quotes[0][4],quotes[0][6]):
                args=(*args[:4],args[4]*(1-ease(2.88,3.39,self.t)),*args[5:])
            if self.s==3 and y==799:y=775
            if self.s==3 and y==919:y=853
            if self.s==80 and txt in ('TIMELINE','1.048596','ζ(s)    n = 59'):return 0
            if self.s in (90,91) and txt=='objective:':return 0
            if self.s==79 and y in (730,777):return 0
            if self.s==83 and txt.startswith('Lean　'):return 0
            if self.s==59 and y==825 and len(str(txt))>0:return 0
            if self.s==59 and txt=='↳':return 0
            if self.s==65 and y>858:return 0
            if self.s==61 and txt=='2024':txt='2024  /  Silver'
            if self.s==68 and txt.startswith('研究版 Claude 将'):txt='Claude 研究版 · 简单零点'
            if self.s==68 and txt=='Re(s) = ½' and x<400:return 0
            if self.s==69:
                if txt.startswith('GPT-6 Astra'):txt='GPT-6 Astra    /    有外力奇点'
                if txt.startswith('OpenAI 约'):txt='约一万个智能体并行求解'
                if txt.startswith('公布分析'):return 0
            if self.s==70 and txt.startswith('论文与'):return 0
            if self.s==71 and txt.startswith('原生同步'):return 0
            if txt=='objective: win':y=835
            if self.s in (7,8) and x<550 and y>875:y=831
            if self.s==5 and (txt=='1974 — 1980' or y==823):return 0
        return super().text(txt,x,y,*args,**kw)
    def legend(self,i):
        c=self.ctx
        self.line_fb.use();self.line_fb.clear()
        self.in_caption=True
        c.enable(gl.BLEND);self.atlas.use(0)
        c.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA,gl.ONE,gl.ONE_MINUS_SRC_ALPHA
        self.vao,self.letters_vao=self.letters_vao,self.vao
        self.ink=(1.,0.,0.);self.aux=(0.,1.,0.);self.acc=(0.,0.,1.)
        self.t=i/60+OFFSET
        if i<5385:verse_flow(self,1052,1012,.5)
        dial(self,i)
        self.flush()
        self.vao,self.letters_vao=self.letters_vao,self.vao
        c.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA
        c.disable(gl.BLEND);self.line_tex.use(1)
        self.in_caption=False
    def studio(self,s,t,back):
        from .stage import prepare
        if 20<=s<=23:
            from .words import draw
            prepare(self,s,t,back,'night')
            draw(self)
            return self.finish()
        if 24<=s<=31:
            from .leaves import draw
            prepare(self,s,t,back,'night')
            draw(self)
            return self.finish()
        if s==88:
            from .returning import recall
            prepare(self,s,t,back,'night')
            recall(self)
            return self.finish()
        if 64<=s<=66:
            from .relay import draw
            prepare(self,s,t,back,'lab' if s==66 else 'night')
            draw(self)
            return self.finish()
        if 49<=s<=57:
            from .bench import draw
            prepare(self,s,t,back,'bench')
            draw(self)
            return self.finish()
        if s in (36,38):
            from .hinge import light
            prepare(self,s,t,back,'night')
            light(self)
            return self.finish()
        return super().studio(s,t,back)
    def take(self,k,f,back):
        s=S[k];u=min(.999999,max(.000001,(f-FR[k])/(FR[k+1]-FR[k])))
        t=lerp(cuts[s-1],cuts[s],u)/60
        if s in (91,92):
            s=91
            t=lerp(cuts[90]+.001,cuts[91]-.001,sat((f-AT[91])/(6792-AT[91])))/60
        # Project one discrete reading per frame, even when the shutter straddles a digit.
        self.index=min(cuts[s]-1,max(cuts[s-1],int(lerp(cuts[s-1],cuts[s],(self.frame_no-FR[k])/(FR[k+1]-FR[k])))))
        self.F=f;self.T=f/60
        self.studio(s,t,back)
    def expose(self,i,n=1):
        c=self.ctx;k=bisect_right(FR,i)-1;s=S[k]
        self.center=s;self.frame_no=i
        c.disable(gl.BLEND|gl.DEPTH_TEST);self.mixfb.use();self.mixfb.clear()
        cross=None
        for m in (k,k+1):
            if S[m] in EDITS and abs(i-FR[m])<EDITS[S[m]][1]/2:cross=m
        mode,w,x,y=EDITS[S[cross]] if cross else (0,0,.5,.5)
        width=.36 if s in (15,16,17,18,21,22,23,24,25,26,27,31,55,56,57,65,66,79,89,90) else .48
        for j in range(n):
            self.tap=j
            f=i+((j+.5)/n-.5)*width
            self.aa=(0.,0.) if n==1 else ((radical(j+1,2)-.5)*1.69/self.w,(radical(j+1,3)-.5)*1.69/self.h)
            q=sat(.5+(f-FR[cross])/w) if cross else 0.
            self.take(cross-1 if cross else k,f,False)
            xp=self.xp;fade=self.fade;flash=self.flash
            if cross:
                self.take(cross,f,True)
                fade=lerp(fade,self.fade,q);flash=lerp(flash,self.flash,q)
            self.mixfb.use();c.enable(gl.BLEND);c.blend_func=gl.ONE,gl.ONE
            self.surface0.use(0);self.surface1.use(1)
            pg=self.mixer.program;pg['weight']=1/n;pg['motion']=(0.,0.,q,mode)
            pg['nextTransform']=self.xp;pg['emulsion']=0.
            pg['iris']=(x,y,fade,flash);pg['transform']=xp
            self.mixer.render(vertices=3);c.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA
        c.disable(gl.BLEND|gl.DEPTH_TEST);self.legend(i)
        self.output.use()
        self.mixtex.build_mipmaps(max_level=6);self.mixtex.use(0)
        glow=.122 if s in (4,7,9,14,28,29,30,31,51,54,58,62,66,70,82,84,85,87) else .276
        if s in (36,38):glow=.223
        if 52<=s<=54 or (s==49 and i<3329):glow=.105
        self.dev.program['warm']=1. if 58<=s<=92 else 0.
        self.dev.program['expo']=(i/60,glow,.0 if s in (73,92) else .032,1.-ease(6786,6789,i))
        self.dev.render(vertices=3)
        return self.output.read(components=4,alignment=1,dtype='f2' if self.deep else 'f1')
