float mat=T*60.;
    if(mat>=9592.&&mat<9953.){
        float roll=mc3(9592.,9617.,mat);
        float front=xy.x+.226*xy.y+266.-2741.*roll;
        float printMove=mc3(9762.,9807.,mat);
        float fold=mc3(9863.,9901.,mat);
        float flex=sin(pi*fold);
        vec2 anchor=mix(vec2(960.,540.),vec2(1208.,464.),printMove);
        vec2 q=rot(.024*printMove)*(xy-anchor);
        vec2 surface=chatCoords(xy);
        q=mix(q,surface-vec2(302.,-25.-395.*mc3(9921.,9945.,mat)),fold);
        q=rot(.067*flex)*q;
        float z=mix(1.002-.342*printMove,.214,fold);
        q/=z*(1.+.000067*q.x*printMove-.000073*q.y*flex);
        float cut=rounded(q,vec2(960.,540.),3.+79.*fold);
        vec2 st=q/vec2(1920.,1080.)+.5;
        vec3 case10=desk*(1.-printMove*.63*gauss(xy.x-163.,497.));
        vec3 back=mat<9871.?case10:mix(case10,messenger(xy,desk),mc3(9871.,9893.,mat));
        vec3 pic=texture(puppet,vec2(st.x,1.-st.y)).rgb;
        // Portrait, chair, crystal plinth and contact shadows all come from the
        // same camera. The amber lines recede only where the set receives light.
        vec2 lq=xy-vec2(481.,427.);
        float radius=length(lq);
        float a9=atan(lq.y,lq.x);
        float notch=fract(a9*117.);
        float ticks=(1.-S(.013,.069,abs(notch-.5)))*gauss(radius-439.,19.);
        float m=gauss(radius-468.,1.02)+.59*gauss(radius-486.,.84)+.37*gauss(radius-409.,.84);
        float graticule=mix(.73,1.,noise(xy*.71));
        float open=1.-mc3(9661.,9702.,mat);
        float black=(1.-S(.009,.059,pic.r))*open;
        float fine=gauss(mod(lq.x+28.,69.)-34.5,.81)+gauss(mod(lq.y+16.,69.)-34.5,.81);
        if(open>.0){
            vec2 t10=vec2(st.x,1.-st.y);
            vec3 soft10=textureLod(puppet,t10,2.32).rgb;
            vec3 room10=textureLod(puppet,t10,5.24).rgb;
            float cast10=.67*textureLod(puppet,t10+vec2(.042,.027),7.83).r;
            cast10+=.33*textureLod(puppet,t10+vec2(.073,.096),7.38).r;
            // The offset occlusion falls across the engraved wall. The
            // soft source in the top right spills back around the silhouette.
            float shade10=1.-.42*S(.009,.571,cast10);
            float ray10=gauss(q.x-.427*q.y+121.,259.);
            float pocket10=gauss(q.x+291.,511.)*gauss(q.y+207.,481.);
            vec3 wall10=graticule*(bronze*(.274*m+.402*ticks+.044*fine)+vec3(.047,.041,.037));
            wall10+=bronze*(.047*gauss(radius-344.,181.)+.121*ray10+.053*pocket10);
            wall10+=ivory*.041*gauss(q.x-.427*q.y+481.,19.)*pocket10;
            wall10*=.779+.203*noise(q*.008);
            vec3 scene10=pic+wall10*black*shade10;
            float channel10=abs(soft10.r-pic.r);
            float edge10=S(.016,.124,channel10);
            pic=mix(scene10,soft10,open*edge10*.191*(1.-black));
            pic+=open*(.089*max(room10-pic,.0)+.053*max(soft10-pic,.0));
            pic*=1.-.132*open*S(-312.,393.,q.y)*S(.15,.54,pic.r);
            pic=mix(pic,vec3(dot(pic,vec3(.25,.65,.1))),.094*open);
        }
        pic=mix(pic,imStock(pic,q,cut,T-162.),.42*printMove);
        pic+=ivory*.043*gauss(q.x+.391*q.y+1637.-3380.*fold,173.)*printMove;
        float pin=1.-mc3(.886,1.,fold)*mc3(211.,226.,-surface.y);
        vec3 area=back;
        area*=1.-.622*gauss(max(cut*z-22.,0.),59.-29.*fold)*pin;
        float rim=rounded(q-vec2(4.,9.)/z,vec2(963.,541.),4.+83.*fold);
        area=mix(area,vec3(.287,.227,.138)+.16*noise(q*.043),pin*(1.-fold)*(1.-S(-.78,.56,rim*z)));
        area=mix(area,pic,(1.-S(-.62,.6,cut*z))*pin);
        area+=ivory*.37*gauss(cut*z,1.03)*pin;
        area+=bronze*.117*gauss(cut*z-2.,2.22)*gauss(q.y+443.,177.)*pin;
        c=mix(c,area,1.-S(-112.,159.,front));
        c+=bronze*(.392*gauss(front,1.1)+.122*gauss(front,23.))*sin(pi*roll);
    }
