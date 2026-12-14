// The unfilled sixth cell opens the folded fore-edge of the score sheet.
    // The answer page stays on the table while the opposite side comes up.
    vec3 c=sky;
    float f=.465*mc3(156.008,156.593,T)+.535*mc3(156.421,157.156,T);
    if(f<1.){
        vec2 uv9=xy-vec2(956.,486.);
        float bend=sin(pi*f);
        float phase=uv9.x+.377*uv9.y-1241.+2511.*f;
        float radius9=76.*bend+1.9;
        float z=phase/radius9;
        // The rigid medal stays circular. A strip of the reverse is visible
        // below the ridgeline, casting a short shadow over the sheet.
        // Perspective projection of the sheet near the lifted corner.
        // The inverse arc-length map drives type, rules and borders
        // together so ink cannot float across the bend.
        float peel=.52*f+.48*f*f;
        float radiusPage=687.*bend+1.;
        float tangent9=max(.0,(phase+794.*bend)/radiusPage);
        tangent9=min(.698,tangent9)+.262*(1.-exp(-max(.0,tangent9-.698)/.262));
        float arc9=radiusPage*(asin(tangent9)-tangent9);
        float relief9=1.-sqrt(1.-tangent9*tangent9);
        vec2 roll9=normalize(vec2(1.,.377))*arc9;
        roll9+=vec2(-17.,-189.+.179*uv9.y)*relief9*bend;
        vec2 drag9=xy+roll9-vec2(62.,618.)+vec2(168.,51.)*peel;
        drag9=rot(.096*peel)*drag9;
        drag9/=1.-.042*peel;
        c=paperDesk(drag9+vec2(62.,618.));
        c*=1.-.286*relief9*bend;
        c+=ivory*.083*gauss(tangent9-.754,.133)*bend;
        float flap=1.-S(-.07,.07,-z-.826);
        float gutter=gauss(z+1.379,.473);
        float fade9=mc3(.02,.41,bend);
        c*=1.-fade9*(.461*gutter+.22*gauss(z+.873,.131));
        float paperY=uv9.y-.377*uv9.x;
        vec3 back=imStock(vec3(.658,.588,.493),vec2(phase,paperY),phase,T-156.);
        back*=.553+.312*gauss(z+.274,.461)+.153*gauss(z+.174,.098);
        back*=1.-.221*gauss(z+.694,.061)-.291*gauss(z+.568,.014);
        c=mix(c,back,flap*fade9);
        c+=ivory*.051*gauss(z+.222,.11)*bend;
        if(f>.0){
            vec3 archive=corridor9(xy);
            float penumbra9=gauss(phase-61.*bend,87.);
            archive*=1.-.684*bend*penumbra9;
            archive+=bronze*.077*bend*gauss(phase-186.,96.);
            float edge=gauss(phase-1.6,2.01)*.26+gauss(phase+5.,.94)*.59;
            float nearHot=gauss(uv9.y-278.+636.*mc3(.47,.94,f),53.);
            c=mix(c,archive,S(-1.1,1.1,phase));
            c+=bend*(bronze*edge+fire*.927*nearHot*gauss(phase,3.1));
            c+=bronze*.046*bend*gauss(phase,34.);
        }
    }else c=corridor9(xy);
