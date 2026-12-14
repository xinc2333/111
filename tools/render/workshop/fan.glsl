// Pull a fan of actual pages from the file receipt, then lay out the
    // same four textures that feed the sixteen compile windows.
    if(T>166.659&&T<168.947){
        // Focus from the attachment to the four leaves. At the end all four
        // centres and their magnifications match the first compiler plates.
        float rack10=mc3(166.803,167.797,T)*(1.-mc3(168.526,169.267,T));
        float magnify10=1.+.216*rack10;
        vec2 chair_10=vec2(1288.,535.)-rack10*vec2(304.,31.);
        vec2 photo10=rot(.008)*(xy-chair_10)/magnify10;
        photo10/=1.+photo10.x*.000021*.43;
        vec2 sheets10=vec2(556.,312.75);
        vec2 origin10=vec2(364.,546.)-vec2(144.,22.)*mc3(166.803,167.538,T);
        vec2 root10=(origin10-chair_10)/magnify10;
        float reading10=mc3(167.117,167.557,T)*(1.-mc3(168.524,168.889,T));
        for(int j=3;j>=0;j--){
            float k10=float(j);
            vec2 ij10=vec2(mod(k10,2.),floor(.5*k10));
            vec2 final10=(ij10-.5)*sheets10;
            // Fan at half beats; a full beat for the eye on each statistic.
            float beat10=60./167.001;
            float launch10=166.673+.5*beat10*k10;
            float pop10=mc3(launch10,launch10+.517,T);
            float age10=T-167.206-beat10*k10;
            float beam10=mc3(-.118,.084,age10)*(1.-mc3(.235,.446,age10));
            float tell10=mc3(-.016,.283,age10);
            float tap10=strike(.013,.274,pop10);
            if(pop10<.001)continue;
            float fly10=sin(pi*pop10);
            vec2 track10=mix(root10,final10,pop10);
            track10.y+=fly10*(36.-71.*ij10.y)-2.*beam10;
            track10+=(ij10-.5)*vec2(8.,4.)*beam10;
            vec2 leaf10=rot((.039*k10-.188)*fly10-.006*beam10)*(photo10-track10);
            float zoom10=.061+.939*pop10+.022*beam10;
            leaf10/=zoom10;
            float rim10=rounded(leaf10,sheets10*vec2(.477,.459),4.);
            float edge10=rim10*zoom10;
            c*=1.-.397*gauss(max(0.,edge10-4.),23.)*tap10;
            if(edge10>12.)continue;
            vec2 key10=clamp(leaf10/(sheets10*vec2(.952,.915))+.5,.002,.998);
            vec2 pick10=(key10+ij10)*.5;
            float mip10=clamp(log2(1.69/max(magnify10*zoom10,.001)),0.,4.);
            vec3 actual10=textureLod(slides,vec2(pick10.x,1.-pick10.y),mip10).rgb;
            float streak10=gauss(photo10.x+photo10.y*.25+221.+119.*cos(2.2*T),107.);
            actual10*=.92+.046*noise(leaf10*.56)+.052*gauss(leaf10.x+leaf10.y*.73+97.,64.);
            actual10+=ivory*(.028*streak10+.011*noise(photo10*.532));
            actual10*=1.-.224*reading10*(1.-beam10);
            // The glint traces a different piece of evidence on every page.
            // A percentage, three milestones, two checks, then the Gantt.
            vec2 paper10=key10*vec2(960.,540.);
            vec2 cursor10=vec2(mix(65.,813.,tell10),455.);
            if(j==1)cursor10=vec2(mix(73.,888.,tell10),393.);
            if(j==2)cursor10=vec2(389.,mix(229.,355.,tell10));
            if(j==3){
                // Follow the Gantt bars, changing lanes only at their ends.
                float lane10=S(.302,.378,tell10)+S(.68,.754,tell10);
                float week10=min(1.5,5.*tell10)-.25*S(.302,.378,tell10)
                             +1.5*clamp((tell10-.378)/.302,0.,1.)
                             +.25*S(.68,.754,tell10)+max(0.,(tell10-.754)/.246);
                cursor10=vec2(335.+139.*week10,364.+46.*lane10);
            }
            float d10=length(paper10-cursor10);
            float highlight10=gauss(d10,6.2)+.28*gauss(d10,18.)+.089*gauss(d10,69.);
            actual10+=beam10*vec3(.96,.497,.142)*highlight10;
            if(j==1||j==2)actual10*=1.+.093*beam10;
            vec3 ed10=mix(vec3(.164,.123,.091),actual10,1.-S(-.91,.91,edge10));
            c=mix(c,ed10,tap10*(1.-S(1.,3.,edge10)));
            c+=bronze*tap10*(.215+.32*streak10+.611*beam10)*gauss(edge10,1.06);
        }
    }
