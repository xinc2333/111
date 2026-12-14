
// This line shares the old optical track at the splice. At the first rest its
// tail reaches the sphere. The other direction starts exactly 320 ms later.
float ink=S(5.003,5.402,t);
float speakTime=song-.00037*min(.0,p.x-1280.);
float answerTime=song-.00043*abs(p.x-1280.);
float ask=S(85.37,85.73,speakTime)*(1.-S(86.943,87.128,speakTime));
float answer=S(87.448,87.594,answerTime)*(1.-S(88.92,89.236,answerTime));
float swing=ask+answer;
float head=gp(speakTime-87.044,.048)+gp(answerTime-87.523,.051);
float bar=S(585.,935.,p.x);
float x=p.x/1920.;
vec2 w=texture(trace,vec2(x,.5)).rg;
vec2 twin=texture(trace,vec2(1.-x,.5)).rg;
vec3 gold=vec3(1.33,.887,.46);
vec3 tone=mix(gold,orange,S(87.23,87.459,song));
float y=mix(477.,462.,ink);
float ph=abs(p.y-y);
float big=mix(4.+58.*abs(w.x),(.72+116.*abs(w.x)*bar*(.16+.84*swing)),ink);
float settle=1.-S(89.21,89.952,song);
c+=orange*(.19*gp(ph,35.)+(.91-.574*ink)*(1.-S(big,big+1.7,ph)))*k*settle;
c+=ivory*.34*(1.-ink)*k*gp(ph-44.,1.);
float whole=S(85.107,85.478,song);
float echo=gp(length(q)-313.-(song-87.448)*231.,2.41)*S(87.443,87.53,song)*(1.-S(87.61,88.36,song));
c+=orange*echo*.657;
for(int j=-2;j<=2;j++){
   float side=float(j)*.362;
   float envelope=mix(.106,.46+.78*exp(-sq((p.x-1239.)/419.)),S(463.,875.,p.x));
   float ph1=sin(p.x*.016-song*15.+side)*cos(p.x*.008-song*8.);
   float ph2=sin(p.x*.021+song*17.+side)*cos(p.x*.004+song*7.);
   float displacement=(ask*(ph1+.12*w.y)+answer*(ph2+.127*twin.y))*(87.+139.*pulse)*envelope;
   float stroke=p.y-y-displacement-1.1*side;
   c+=mix(tone,ivory,.27+.17*side)*(.57*gp(stroke,1.48)+.098*gp(stroke,8.13))*ink*(.2+.75*swing)*settle;
}
c+=ivory*(.57*gp(ph,2.)+.26*gp(ph,19.))*head*whole;
