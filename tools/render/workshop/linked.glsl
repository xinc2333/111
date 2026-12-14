    // The kernel job comes forward from the bottom right. Invert the
    // camera projection at that cell so the first visible sample is the
    // very same piece of ink, even across the end of the roll.
    if(final10>.0){
        vec2 origin10=zone*.375;
        vec2 tiltFull10=tilt10+vec2(.000021*(.43+team),0.);
        float depth10=1./max(.1,1.-dot(tiltFull10,origin10));
        vec2 seated10=center+rot(-angle10)*origin10*depth10;
        float lift10=sin(pi*final10);
        vec2 seat10=mix(seated10,vec2(1298.,513.),final10);
        seat10.y-=lift10*54.;
        vec2 plane10=rot(angle10*(1.-final10)-.031*final10-.026*lift10)*(xy-seat10);
        plane10/=max(.55,1.+dot(plane10,tiltFull10)*(.84-.67*final10));
        vec2 span10=mix(zone*.25*depth10,vec2(834.,469.13),final10);
        vec2 uv10=clamp(plane10/span10+.5,.01,.99);
        vec2 pick10=.25*(uv10+3.);
        float d10=rounded(plane10,span10*vec2(.485,.476),2.7);
        float show10=mc3(.0,.13,final10);
        float shadow10=gauss(max(0.,d10-5.),18.+88.*final10);
        c*=1.-show10*(.87*shadow10+.07);
        if(d10<6.){
            vec3 ink10=texture(workers,vec2(pick10.x,1.-pick10.y)).rgb;
            vec3 type10=textureLod(slides,vec2(uv10.x,1.-uv10.y),
                                      log2(1740./span10.x)).rgb;
            // A single etched edge changes the type scale as the glass
            // rises. A dissolve would superimpose two terminal listings.
            float register10=uv10.x+.22*uv10.y+.1-1.45*mc3(.05,.48,final10);
            ink10=mix(ink10,type10,1.-S(-.003,.003,register10));
            ink10+=bronze*.69*gauss(register10,.0028);
            float sweep10=plane10.x+.26*plane10.y+401.-936.*final10;
            ink10+=bronze*(.078*gauss(sweep10,168.)+.016*noise(plane10*vec2(.041,.89)));
            ink10+=bronze*.067*gauss(plane10.y-153.,26.)*final10;
            c=mix(c,ink10,(1.-S(-.89,.89,d10))*show10);
            c+=bronze*gauss(d10,.86)*(.71+.25*lift10)*show10;
        }
    }
