"""Run python3 generate.py from this directory. Icons are embedded for GitHub."""
from hashlib import sha256
import json
import re
from pathlib import Path
from html import escape
from textwrap import wrap

site = 'https://aryannverse.vercel.app'
gh = 'https://github.com/aryannverse'
resume = 'https://drive.google.com/file/d/17WZSdia8nSppIF4iLty3egXvXF4ujDk9/view?usp=sharing'
mail = 'mailto:aryannverse@gmail.com'
linkedin = 'https://www.linkedin.com/in/aryannnnverma/'
icons = json.loads(Path('icons.json').read_text())
assets = Path('assets')
assets.mkdir(exist_ok=True)
md = ''
bold = 'font-weight="bold"'
center = 'text-anchor="middle"'
css = """
@media (prefers-reduced-motion:no-preference){
.pulse{animation:glow 4s ease-in-out infinite}
.float{animation:bob 4s ease-in-out infinite}
.blink{transform-origin:0 12px;animation:blink 6s infinite}
.glide{animation:glide 3s ease-in-out infinite}
.orbit{transform-box:fill-box;transform-origin:center;animation:spin 20s linear infinite}
.track{animation:scroll 34s linear infinite}
.back{animation:scroll 43s linear infinite reverse}
.travel{animation:travel 8s ease-in-out infinite}
.beacon{animation:beacon 2s ease-out infinite}
.bounce{animation:lift 7s ease-in-out infinite}
.flow{animation:flow 9s linear infinite}
.meter{transform-box:fill-box;transform-origin:left;animation:meter 7s ease-in-out infinite}
}
@keyframes glow{50%{opacity:.25}}
@keyframes bob{50%{transform:translateY(-8px)}}
@keyframes blink{0%,92%,96%,100%{transform:scaleY(1)}94%{transform:scaleY(.08)}}
@keyframes glide{50%{transform:translate(4px,-4px)}}
@keyframes spin{to{transform:rotate(360deg)}}
@keyframes scroll{to{transform:translateX(-1440px)}}
@keyframes travel{0%{transform:translateY(var(--distance));opacity:0}5%,93%{opacity:1}100%{transform:translateY(0);opacity:0}}
@keyframes beacon{0%{r:7px;opacity:.8}100%{r:22px;opacity:0}}
@keyframes lift{0%,16%,100%{transform:translateY(0)}8%{transform:translateY(-6px)}}
@keyframes flow{to{stroke-dashoffset:-144}}
@keyframes meter{0%,100%{transform:scaleX(.12)}35%,75%{transform:scaleX(1)}}
"""

def rect(x,y,w,h,c,r=15,extra=''):
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" rx="{r}" {extra}/>')


def txt(x,y,s,n,c,face='Arial',attr=''):
    out.append(f'<text x="{x}" y="{y}" font-family="{face}, {"serif" if face=="Georgia" else "sans-serif"}" font-size="{n}" fill="{c}" {attr}>{escape(s)}</text>')
    alt.append(s)


def circle(x,y,r,c,attr=''):
    out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {attr}/>')


def icon(key,x,y,size,color=None,anim='',delay=0):
    iw,ih,body=icons[key]
    # Use light monochrome marks for logos designed for a white canvas.
    if key in ('github','modelcontextprotocol','ollama','express','nextdotjs','cursor','notion','langchain-icon'):
        body=re.sub('fill="#[0-9a-fA-F]+"','fill="#f5f5f5"',body)
        body='<g fill="#f5f5f5">'+body+'</g>'
    for old,new in (('#130754','#B9AFFF'),('#00546b','#68C4F3'),('#003B57','#71CAFA'),('#2f2707','#F5F5F5'),('#050505','#F5F5F5')):
        body=body.replace(old,new)
    # IDs for gradients must remain unique when a logo repeats in a marquee.
    for i in re.findall('id="([^"]+)"',body):
        body=body.replace(i,f'i{len(out)}_{i}')
    body=body.replace('currentColor',color or accent)
    out.append(f'<g transform="translate({x} {y})"><g class="{anim}" style="animation-delay:-{delay}s"><svg width="{size}" height="{size}" viewBox="0 0 {iw} {ih}">{body}</svg></g></g>')


def heading(title,key):
    icon(key,p,32,34,accent,'orbit' if key=='orbit' else 'bounce')
    txt(p+50,61,title,32 if mobile else 36,fg,'Georgia')


def body(x,y,copy,width,size=21):
    lines=wrap(copy,int(width/(size*.538)),break_long_words=False)
    for j,s in enumerate(lines):
        txt(x,y+j*(size+8),s,size,muted)
    return y+len(lines)*(size+8)


def panel(key,draw,url=None):
    global md,out,alt,bg,fg,muted,accent,card,line,red,rose,w,p,mobile
    for mobile in (False,True):
        out,alt=[],[]
        bg,fg,muted,accent,card,line,red,rose=(
            '#1e1e1e','#F7F7F7','#C8C8C8','#FF6468','#282828','#404040','#FF555B','#FF8787')
        w,p=(540,26) if mobile else (1200,46)
        h=draw()
        name=key+('-m' if mobile else '')+'-dark'
        content='\n'.join(out)
        (assets/(name+'.svg')).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><style>{css}</style><rect width="{w}" height="{h}" rx="18" fill="{bg}"/>{content}</svg>\n')
        if not mobile: desc=escape(' '.join(alt))
    version=sha256((assets/(key+'-dark.svg')).read_bytes()).hexdigest()[:10]
    md+='<p align="center">\n'+(f'<a href="{url}">\n' if url else '')+f'''<picture>
  <source media="(min-width: 700px)" srcset="https://raw.githubusercontent.com/aryannverse/aryannverse/main/assets/{key}-dark.svg?v={version}">
  <img width="100%" src="./assets/{key}-m-dark.svg" alt="{desc}">
</picture>
'''+('</a>\n' if url else '')+'</p>\n\n'


def hero():
    circle(p+8,45,7,red)
    circle(p+8,45,7,'none',f'stroke="{red}" stroke-width="2" class="beacon"')
    txt(p+30,52,'NEW DELHI, INDIA    /    OPEN WORLDWIDE',17,muted,attr='letter-spacing="1"')
    txt(p,126,"Hi, I’m Aryan Verma",47 if mobile else 57,fg,'Georgia')
    txt(p,181,'AI systems & data science',36 if mobile else 43,accent,'Georgia','font-style="italic"')
    txt(p,226,'Product design & UI/UX',35 if mobile else 40,fg,'Georgia')
    icon('briefcase-business',p,265,25,red)
    txt(p+36,286,'AI Systems Engineering Intern',21,fg)
    txt(p+36,317,'Ninebar.ai  ·  CS class of 2027',21,muted)
    for i in range(27 if mobile else 29):
        for j in range(8 if mobile else 14):
            x,y=(32+18*i,370+18*j) if mobile else (655+17*i,67+17*j)
            rect(x,y,13,13,accent if (i*17+j*7)%11<4 else line,3,f'class="pulse" style="animation-delay:-{(i*7+j*3)%40/10}s"')
    x,y,k=(265,436,1.07) if mobile else (900,185,1.32)
    out.append(f'<g transform="translate({x} {y}) scale({k})"><g class="float"><path d="M-66 24 L-64 -61 L-24 -36 Q0 -42 24 -36 L64 -61 L66 24 Q58 64 0 64 Q-58 64 -66 24Z" fill="{card}" stroke="{accent}" stroke-width="5"/>')
    rect(-53,-13,106,52,bg,23)
    for a in [-24,24]:
        rect(a-6,0,12,24,accent,6,'class="blink"')
    out.append(f'<path d="M-8 23 Q0 32 8 23" stroke="{fg}" stroke-width="3" fill="none"/></g></g>')
    for dx,dy,name,c in [(-166,-66,'code-xml',red),(108,21,'pen-tool',rose),(91,-85,'sparkles',accent)]:
        circle(x+dx+22,y+dy+22,32,card)
        icon(name,x+dx+4,y+dy+4,36,c,'bounce',abs(dx)%6)
    return 542 if mobile else 365


def buttons(items):
    global md,out,alt
    md+='<p align="center">\n'
    for key,name,url in items:
        out,alt=[],[]
        rect(1,1,176,50,'#1e1e1e',25,'stroke="#FF555B"')
        icon(key,17,15,22,'#FF6468','bounce')
        txt(86,32,name,16,'#FFFFFF',attr=center+' '+bold)
        icon('arrow-up-right',142,17,18,'#FF6468','glide')
        (assets/('btn-'+key+'.svg')).write_text('<svg xmlns="http://www.w3.org/2000/svg" width="178" height="52" viewBox="0 0 178 52"><style>'+css+'</style>'+''.join(out)+'</svg>\n')
        md+=f'  <a href="{url}"><img height="40" src="./assets/btn-{key}.svg" alt="{name}"></a>\n'
    md+='</p>\n\n'


def banner():
    # A two-lane ticker under the portfolio link. The repeated strip is exactly 1440px.
    y=163 if mobile else 112
    txt(p,55,'Explore my portfolio',36,fg,'Georgia')
    txt(p,88,'22 projects   /   48 photos   /   playlists',19,muted)
    left,top=(p,107) if mobile else (803,27)
    rect(left,top,351,49,accent,25)
    icon('globe',left+18,top+11,26,bg,'bounce')
    txt(left+57,top+32,'aryannverse.vercel.app',21,bg,attr=bold)
    icon('arrow-up-right',left+300,top+12,26,bg,'glide')
    for j,lane in enumerate([
        [('brain-circuit','AI systems'),('database','Data science'),('pen-tool','UI / UX'),('network','Agents'),('flask-conical','Research'),('camera','Photography')],
        [('terminal','Python'),('workflow','LangGraph'),('sparkles','Gemini'),('layers','PyTorch'),('blocks','Next.js'),('waypoints','Figma')]]):
        rect(0,y,w,51,card if j==0 else bg,0)
        out.append(f'<g class="{["track","back"][j]}">')
        for i in range(12):
            key,label=lane[i%6]
            icon(key,24+240*i,y+13,25,[accent,red,rose][i%3])
            txt(65+240*i,y+34,label,23,fg,'Georgia')
        out.append('</g>')
        y+=52
    alt[:]=['Visit aryannverse.vercel.app for 22 projects, 48 photos and music.']
    return y+8


def impact():
    heading('Impact','chart-no-axes-combined')
    cols=2 if mobile else 4
    width=(w-2*p-16*(cols-1))//cols
    for i,(key,num,copy) in enumerate([
        ('timer','50 → 18','minutes to find a root cause at Ericsson'),
        ('workflow','10','production agents at Azalio'),
        ('users','1,500+','members at IEEE CS MUJ'),
        ('microscope','24,000','generations in my clinical safety study')]):
        x,y=p+i%cols*(width+16),94+i//cols*190
        c=[accent,red,rose,accent][i]
        rect(x,y,width,174,card)
        icon(key,x+width-48,y+23,28,c,'bounce',i)
        txt(x+16,y+51,num,36,c,'Georgia')
        body(x+16,y+85,copy,width-29,19)
        rect(x+16,y+155,width-32,4,line,2)
        rect(x+16,y+155,width-32,4,c,2,f'class="meter" style="animation-delay:-{i}s"')
    return y+205


def experience():
    heading('Experience & leadership','route')
    rows=[
        ('ZS','Incoming Decision Analysis Associate','Starts June 2027','','chart-no-axes-combined'),
        ('Ninebar.ai','AI Systems Engineering Intern','Aug 2026 – Present','Building AI systems at Ninebar.ai.','cpu'),
        ('Ericsson','AI & Integrations Intern','Jun – Aug 2026','Built a Llama 3.3 log analysis service for 12 engineers, MCP servers for GitLab, Nexus and SonarQube, and a CI/CD pipeline.','radio'),
        ('Azalio Technologies','AI/ML Intern','Dec 2025 – Mar 2026','Shipped 10 agents with LangGraph and Gemini. Each client team saved four hours of data entry per week.','workflow'),
        ('IEEE Computer Society MUJ','Managing Director','May 2025 – Apr 2026','Led 150+ volunteers, ran 10+ national events and designed the branding for hackathons, datathons and talks.','users'),
        ('Hibilter IT Systems','ML & UI/UX Intern','Dec 2024 – Mar 2025','Increased data throughput by 30%, deployed models on Azure and designed 100+ wireframes and prototypes.','database'),
        ('StepNex Technologies','UI/UX Intern','Oct 2024 – Apr 2025','Designed 90+ screens for an education ERP used by 2,000+ people. Onboarding took 25% less time.','pen-tool')]
    axis=p+13 if mobile else 305
    x=axis+34
    y=96
    for i,(org,role,date,copy,key) in enumerate(rows):
        c=[rose,red,accent][i%3]
        mid=y+35
        if i==0: first=mid
        else:
            rect(axis-1,last,2,mid-last,line,0)
            out.append(f'<path d="M{axis} {mid} V{last}" stroke="{accent}" stroke-width="2" stroke-dasharray="4 12" class="flow"/>')
        last=mid
        circle(axis,mid,10,bg,f'stroke="{c}" stroke-width="3"')
        circle(axis,mid,4,c)
        if date.endswith("Present"): circle(axis,mid,7,'none',f'stroke="{red}" stroke-width="3" class="beacon"')
        width=w-p-x
        h= (130 if mobile else 97)+29*len(wrap(copy,int((width-40)/(21*.538)),break_long_words=False))
        rect(x,y,width,h,card)
        if mobile:
            txt(x+20,mid,date,19,c,attr=bold)
            icon(key,x+width-51,y+13,29,c,'bounce',i)
        else:
            txt(p,mid+7,date,20,c,attr=bold)
            icon(key,x+width-62,y+20,36,c,'bounce',i)
        top=y+(70 if mobile else 37)
        txt(x+20,top,org,26 if mobile else 30,fg,'Georgia')
        txt(x+20,top+31,role,21,c)
        body(x+20,top+64,copy,width-40)
        y+=h+16
    circle(axis,first,6,fg,f'class="travel" style="--distance:{last-first}px"')
    return y+15


# Each row is a set of logo keys and short accessible captions.
stack_rows=[
('Languages', 'python:Python c:C c-plusplus:C++ database:SQL javascript:JavaScript typescript-icon:TypeScript html-5:HTML css:CSS'),
('Machine learning', 'pytorch-icon:PyTorch tensorflow:TensorFlow keras:Keras scikitlearn:scikit-learn hugging-face-icon:Hugging_Face opencv:OpenCV tree-pine:XGBoost scan-text:NLTK'),
('LLMs & agents', 'langchain-icon:LangChain langgraph:LangGraph modelcontextprotocol:MCP claude-icon:Claude_Code google-gemini-icon:Gemini ollama:Ollama pydantic-icon:Pydantic n8n:n8n'),
('Data & visualization','numpy:NumPy pandas-icon:pandas matplotlib-icon:Matplotlib seaborn-icon:Seaborn jupyter:Jupyter googlecolab:Colab streamlit:Streamlit azure-icon:Azure_ML'),
('Web & APIs','react:React nextdotjs:Next.js tailwindcss-icon:Tailwind bootstrap:Bootstrap express:Express fastapi-icon:FastAPI framer:Framer code-xml:REST'),
('Databases & DevOps','sqlite:SQLite duckdb-icon:DuckDB mysql-icon:MySQL mongodb-icon:MongoDB docker-icon:Docker gitlab-icon:GitLab_CI sonarqube:SonarQube blocks:Nexus'),
('Development', 'git:Git github:GitHub linux-tux:Linux visual-studio-code:VS_Code pycharm:PyCharm webstorm:WebStorm intellij-idea:IntelliJ cursor:Cursor'),
('Design & hardware','figma:Figma adobe-xd:Adobe_XD adobe-photoshop:Photoshop adobe-illustrator:Illustrator blender:Blender canva:Canva arduino:Arduino raspberry-pi:Raspberry_Pi'),
('AI & collaboration','perplexity:Perplexity sparkles:AI_Foundry notion:Notion jira:Jira discord:Discord network:CNNs layers:Transformers badge-check:Evaluation')]


def stack():
    heading('Technologies & tools','blocks')
    y=89
    cols=4 if mobile else 8
    tile=(w-2*p)/cols
    for j,(title,items) in enumerate(stack_rows):
        txt(p,y+21,title,22,accent,attr=bold)
        y+=40
        for i,pair in enumerate(items.split()):
            key,label=pair.split(':')
            x=p+tile*(i%cols)+tile/2
            top=y+109*(i//cols)
            rect(x-34,top,68,64,'#292929',16,'stroke="#414141"')
            icon(key,x-21,top+11,42,'#FF6468','bounce',round((7-i)*.36+j*.2,2))
            txt(x,top+89,label.replace('_',' '),17 if mobile else 18,fg,attr=center)
        y+=109*(8//cols)+6
    return y+8


def cards(title,symbol,rows,cols=2):
    heading(title,symbol)
    count=1 if mobile else cols
    cw=(w-2*p-16*(count-1))//count
    y=94
    for start in range(0,len(rows),count):
        chunk=rows[start:start+count]
        lines=[wrap(b,int((cw-44)/(21*.538)),break_long_words=False) for key,a,b in chunk]
        rh=85+29*max(map(len,lines))
        for i,(key,title,copy) in enumerate(chunk):
            x=p+i*(cw+16)
            c=[accent,red,rose][(start+i)%3]
            rect(x,y,cw,rh,card,14,f'stroke="{line}"')
            icon(key,x+21,y+20,31,c,'bounce',start+i)
            txt(x+65,y+45,title,26,fg,'Georgia')
            body(x+21,y+81,copy,cw-44)
        y+=rh+16
    return y+16


def work():
    heading('Selected projects','layers')
    rows=[
        ('Veritas','Hybrid retrieval','Three critics check each answer against the search results. A fourth agent makes the final call.'),
        ('LLMOps Guardrails','LLM security','A gateway checks prompts for personal data and injection attempts before they reach a model.'),
        ('SLM Clinical Safety','ICAIN 2026','I tested how quantization changes rural triage answers across three small language models.'),
        ('GitLab MCP Server','Developer tools','218 tools across 20 toolsets, with on-demand loading and three safety tiers.'),
        ('Neural Vol Surface','Quantitative finance','A neural network forecasts how option volatility varies with strike price and time to expiry.'),
        ('Miraki','Product design','I designed a way for students to find projects by skill, subject and institution.')]
    count=1 if mobile else 2
    cw=(w-2*p-16*(count-1))//count
    y=94
    for start in range(0,len(rows),count):
        chunk=rows[start:start+count]
        rh=169+29*max(len(wrap(s,int((cw-44)/(21*.538)))) for _,_,s in chunk)
        for i,(name,tag,copy) in enumerate(chunk):
            x=p+i*(cw+16)
            j=start+i
            c=[accent,red,rose][j%3]
            rect(x,y,cw,rh,card)
            # Miniature animated schematics for each project.
            rect(x+18,y+17,cw-36,65,bg,12)
            if j in (0,3):
                for a in [-1,0,1]:
                    out.append(f'<path d="M{x+64} {y+49} C{x+150} {y+49} {x+125} {y+49+21*a} {x+cw/2} {y+49+21*a} S{x+cw-155} {y+49} {x+cw-64} {y+49}" stroke="{c}" stroke-width="2" fill="none" stroke-dasharray="8 4" class="flow"/>')
                    circle(x+cw/2,y+49+21*a,5,c)
                icon('network' if not j else 'git-branch',x+29,y+34,30,c)
                icon('badge-check' if not j else 'terminal',x+cw-60,y+34,30,c)
            elif j in (1,5):
                for k in range(9):
                    if k==4: continue
                    rect(x+37+(cw-94)*k/8,y+32,22,35,line if k%3 else c,6,f'class="bounce" style="animation-delay:-{(9-k)*.35}s"')
                icon('shield-check' if j==1 else 'pen-tool',x+cw/2-19,y+30,38,c,'float')
            else:
                for k in range(33):
                    bar=8+((k-16)**2%39 if j==2 else (k-16)**2/7)
                    rect(x+34+(cw-76)*k/32,y+71-bar,7,bar,c if k%4 else accent,3,f'class="bounce" style="animation-delay:-{(33-k)*.15}s"')
            txt(x+21,y+117,name,28,fg,'Georgia')
            txt(x+21,y+147,tag,19,c,attr=bold)
            body(x+21,y+181,copy,cw-44)
        y+=rh+16
    rect(p,y,w-2*p,62,accent,31)
    icon('gallery-horizontal',p+25,y+16,30,bg)
    txt(w/2,y+40,'Browse all 22 projects',25,bg,attr=center+' '+bold)
    icon('arrow-up-right',w-p-55,y+16,30,bg,'glide')
    return y+92


def contact():
    heading('Let’s work together','mail')
    end=body(p,110,'I’m open to ML, data science and product roles worldwide, as well as freelance design projects.',w-2*p if mobile else 704,23)
    rect(p,end+6,363,55,accent,28)
    txt(p+24,end+41,'aryannverse@gmail.com',22,bg,attr=bold)
    icon('arrow-up-right',p+308,end+20,28,bg,'glide')
    if not mobile:
        for i in range(33):
            h=15+(i*19)%70
            rect(804+10*i,128-h/2,5,h,[rose,accent,red][i%3],3,f'class="bounce" style="animation-delay:-{i*.2}s"')
    return end+95


panel('hero',hero,site)
buttons([('globe','Portfolio',site),('file-text','Résumé',resume),('linkedin-icon','LinkedIn',linkedin),('mail','Email',mail),('layers','Projects',site+'/work')])
panel('banner',banner,site)
panel('impact',impact)
panel('experience',experience,site+'/#experience')
panel('stack',stack)
panel('work',work,site+'/work')
buttons([(key,label,gh+'/'+repo) for key,label,repo in [
    ('network','Veritas','Veritas'),('shield-check','Guardrails','LLMOps-Guardrails-Gateway'),
    ('microscope','Research','slm-clinical-safety-quantization'),('git-branch','GitLab MCP','Custom-GitLab-MCP'),
    ('chart-no-axes-combined','Volatility','Neural-Volatility-Surface-Forecaster')]]+
    [('pen-tool','Miraki',site+'/work#w-4-20')])
md+="""<details>
<summary><b>More projects</b></summary>

[Leukemia detection](https://github.com/aryannverse/Leukemia-Detection-Using-DenseNet121-CNN) · [BSM option pricing](https://github.com/aryannverse/BSM-Option-Pricing-Model) · [Genesis 5.0](https://aryannverse.vercel.app/work#w-5-21) · [Hackerzstreet 3.0](https://aryannverse.vercel.app/work#w-5-22)

</details>

"""
panel('approach',lambda:cards('How I work','waypoints',[
    ('database','Explore','I use Python and SQL to check data quality, find patterns and choose features to test.'),
    ('brain-circuit','Model','I train and evaluate models for tasks like classifying blood cell images and translating sign language.'),
    ('pen-tool','Design','I sketch workflows in Figma and use Streamlit to let people try a model with their own data.')],3))
panel('study',lambda:cards('Education & recognition','graduation-cap',[
    ('landmark','Manipal University Jaipur','Computer Science, AI & ML  ·  Class of 2027. CGPA 8.93. Three Dean’s List honors and two SCSE Excellence Awards.'),
    ('award','Research & patents','Paper accepted at ICAIN 2026 on clinical safety in small models. Patent filed for Indian Sign Language translation using LiDAR and a CNN-Transformer.'),
    ('book-open','NPTEL & Coursera','Introduction to Python, Machine Learning, Design & Analysis of Algorithms, Deep Learning and Agile with Atlassian Jira.'),
    ('badge-check','Cloud & networking','AWS Cloud Foundations, Oracle Database Foundations and Cisco courses in CCNA, networking, modern AI and Python.')]))
panel('now',lambda:cards('Current focus','orbit',[
    ('workflow','Building','AI agents, log analysis platforms and developer tools.'),
    ('layers','Learning','Distributed systems, backend architecture and CI/CD with Nexus.'),
    ('camera','Off the clock','Photography, playlists and brand identities like Genesis 5.0 and Hackerzstreet 3.0.')],3),site)
md+='''<details>
<summary><b>GitHub activity &amp; languages</b></summary>

![Contribution activity](https://github-readme-activity-graph.vercel.app/graph?username=aryannverse&bg_color=1e1e1e&color=f7f7f7&line=ff555b&point=ff555b&area=true&hide_border=true)

<p align="center"><img src="https://github-readme-stats-eight-theta.vercel.app/api/top-langs/?username=aryannverse&langs_count=8&layout=compact&bg_color=1e1e1e&title_color=ff6468&text_color=f7f7f7&hide_border=true" alt="Most used languages"></p>

</details>

'''
panel('contact',contact,mail)
buttons([('globe','Portfolio',site),('file-text','Résumé',resume),('linkedin-icon','LinkedIn',linkedin),
         ('instagram','Instagram','https://www.instagram.com/aryannverse/'),
         ('headphones','Music','https://music.apple.com/profile/aryannverse'),('code-xml','All repos',gh+'?tab=repositories')])
md+='<p align="center"><img src="https://komarev.com/ghpvc/?username=aryannverse&style=flat-square&color=d8323c" alt="Profile views"></p>\n'
Path('README.md').write_text(md)
