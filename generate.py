"""Run python3 generate.py from the repository root after editing the profile."""
from pathlib import Path
from html import escape
from textwrap import wrap
site='https://aryannverse.framer.ai'
gh='https://github.com/aryannverse'
nav=[('Portfolio',site),('Résumé','https://drive.google.com/file/d/1I59jUuUt8CY1hUG42pUotw63Z9mzN0Rc/view?usp=sharing'),('LinkedIn','https://www.linkedin.com/in/aryannnnverma/'),('Email','mailto:aryannverse@gmail.com'),('Instagram','https://www.instagram.com/aryannverse'),('Repositories',gh+'?tab=repositories')]
def links(items):
    return '<p align="center">'+' &nbsp;·&nbsp; '.join(f'<a href="{url}">{name}</a>' for name,url in items)+'</p>\n\n'
md=''
def rect(x,y,w,h,c,r=15,extra=''):
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" rx="{r}" {extra}/>')
def txt(x,y,s,n,c,face='Arial',attr=''):
    out.append(f'<text x="{x}" y="{y}" font-family="{face}, {"serif" if face=="Georgia" else "sans-serif"}" font-size="{n}" fill="{c}" {attr}>{escape(s)}</text>')
    alt.append(s)
def panel(key,title='',rows=(),cols=2,url=None):
    global md,out,alt
    for mobile in (False,True):
      for dark in (False,True):
        out,alt=[],[]
        bg,fg,muted,blue,card,line=('#1E1C19','#EFEAE3','#C4BBB0','#9DB5FF','#292723','#403C36') if dark else ('#F4F1EC','#26231F','#5E584F','#3959B7','#FFFDFA','#DFD9D0')
        w,p=(540,26) if mobile else (1200,46)
        if key=='hero':
            h=410 if mobile else 380
            txt(p,62,"Hi, I’m Aryan Verma",36 if mobile else 48,fg,'Georgia')
            txt(p,112,'Machine learning & data science',30 if mobile else 36,blue,'Georgia','font-style="italic"')
            txt(p,155,'Product design & UI/UX',30 if mobile else 36,fg,'Georgia')
            txt(p,207,'Computer science  /  Class of 2027',22,muted)
            txt(p,240,'New Delhi, India  ·  Open worldwide',22,muted)
            for i in range(42 if mobile else 31):
              for j in range(5 if mobile else 13):
                x,y=(20+12*i,324+12*j) if mobile else (646+17*i,74+17*j)
                rect(x,y,9 if mobile else 13,9 if mobile else 13,blue if (i*17+j*7)%11<4 else line,3,f'class="pulse" style="animation-delay:-{(i*7+j*3)%40/10}s"')
            x,y,k=(395,335,.69) if mobile else (894,190,1.32)
            out.append(f'<g transform="translate({x} {y}) scale({k})"><g class="float"><path d="M-66 24 L-64 -61 L-24 -36 Q0 -42 24 -36 L64 -61 L66 24 Q58 64 0 64 Q-58 64 -66 24Z" fill="{card}" stroke="{blue}" stroke-width="5"/>')
            rect(-53,-13,106,52,bg,23)
            for a in [-24,24]:
                rect(a-6,0,12,24,blue,6,'class="blink"')
            out.append(f'<path d="M-8 23 Q0 32 8 23" stroke="{fg}" stroke-width="3" fill="none"/></g></g>')
            if not mobile: txt(p,325,'8.93 CGPA     /     3× Dean’s List     /     Manipal University Jaipur',20,muted)
        else:
            rect(p,36,6,32,blue,3)
            txt(p+20,63,title,34,fg,'Georgia')
            count=(2 if key=='impact' else 1) if mobile else cols
            cw=(w-2*p-16*(count-1))//count
            y=94
            for start in range(0,len(rows),count):
                chunk=rows[start:start+count]
                lines=[wrap(b,int((cw-44)/(21*.535)),break_long_words=False) for a,b in chunk]
                rh=78+29*max(map(len,lines))
                for i,((a,b),ls) in enumerate(zip(chunk,lines)):
                    x=p+i*(cw+16)
                    rect(x,y,cw,rh,card,14,f'stroke="{line}"')
                    txt(x+21,y+40,a,34 if key=='impact' else 26,blue if key=='impact' else fg,'Georgia')
                    for j,l in enumerate(ls): txt(x+21,y+74+29*j,l,21,muted)
                y+=rh+16
            h=y+16
        css="""<style>@media(prefers-reduced-motion:no-preference){.pulse{animation:glow 4s ease-in-out infinite}.float{animation:bob 5s ease-in-out infinite}.blink{transform-origin:0 12px;animation:blink 6s infinite}}@keyframes glow{50%{opacity:.35}}@keyframes bob{50%{transform:translateY(-9px)}}@keyframes blink{0%,92%,96%,100%{transform:scaleY(1)}94%{transform:scaleY(.08)}}</style>""" if key=='hero' else ''
        name=key+('-m' if mobile else '')+('-dark' if dark else '-light')
        Path('assets/'+name+'.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'+css+f'<rect width="{w}" height="{h}" rx="18" fill="{bg}"/>'+'\n'.join(out)+'</svg>\n')
        if not mobile: desc=escape(' '.join(alt))
    md+='<p align="center">\n'+(f'<a href="{url}">\n' if url else '')+f'''<picture>
  <source media="(min-width: 700px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/aryannverse/aryannverse/main/assets/{key}-dark.svg">
  <source media="(min-width: 700px)" srcset="https://raw.githubusercontent.com/aryannverse/aryannverse/main/assets/{key}-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/aryannverse/aryannverse/main/assets/{key}-m-dark.svg">
  <img width="100%" src="./assets/{key}-m-light.svg" alt="{desc}">
</picture>
'''+('</a>\n' if url else '')+'</p>\n\n'
panel('hero',url=site)
md+=links(nav)
panel('impact','Impact',[
('30%','higher data throughput at Hibilter'),('2,000+','people using the ERP at StepNex'),('25%','less time to onboard at StepNex'),('10+','events led with IEEE CS MUJ')],4)
panel('approach','How I work',[
('01   Explore','I use Python and SQL to check data quality, find patterns and decide which features to test.'),
('02   Model','I train and evaluate models, from CNNs for cell images to language tools like Bhasha Sahayak.'),
('03   Design','I sketch workflows in Figma and use Streamlit to let people test a model with their own inputs.')],3)
panel('work','Selected work',[
('Leukemia detection','I trained an EfficientNetB3 classifier on C-NMC microscopy images to distinguish healthy cells from leukemia cells.'),
('BSM option pricing','Change the inputs to the Black–Scholes–Merton model and see how European call and put prices shift across a heatmap.'),
('Miraki','I designed a way for students to find projects by skill, subject and institution.'),
('Genesis 5.0','I developed the visual identity for IEEE MUJ’s technology festival.'),
('Hackerzstreet 3.0','I designed the graphics for a 24-hour hybrid hackathon at IEEE CS MUJ.'),
('Custom GitLab MCP','I build tools that connect AI agents to GitLab workflows through the Model Context Protocol.')],url=site)
md+=links([(a,site+'/work/'+b) for a,b in [('Leukemia CNN','leukemia-detection'),('BSM','bsm-model'),('Miraki','miraki'),('Genesis','genesis'),('Hackerzstreet','hs-3.0')]]+[('GitLab MCP',gh+'/Custom-GitLab-MCP')])
panel('experience','Experience & leadership',[
('Azalio Technology','AI/ML Intern  ·  From Dec 2025. I build agents with LangChain and LangGraph and develop custom MCP servers.'),
('IEEE Computer Society MUJ','Managing Director  ·  From May 2025. I led committees of 60+ and 90+ students and directed branding for technical events.'),
('Hibilter IT Systems','ML & UI/UX Intern  ·  Dec 2024 – Mar 2025. I deployed models on Azure with 95% uptime and created 100+ wireframes and prototypes.'),
('StepNex Technologies','UI/UX Intern  ·  Oct 2024 – Apr 2025. I compared 20+ interfaces and designed 90+ screens for an education ERP.')])
panel('stack','Technologies & tools',[
('Languages','Python, SQL, C, C++, JavaScript, TypeScript, HTML, CSS'),
('Machine learning','TensorFlow, Keras, PyTorch, scikit-learn, XGBoost, CNNs, model evaluation'),
('Data & deployment','pandas, NumPy, Matplotlib, Seaborn, Streamlit, Azure ML and Foundry (basic)'),
('Language & vision','Hugging Face Transformers, NLTK, tokenization, OpenCV, LangChain, LangGraph, MCP'),
('Web & databases','React, Next.js, Tailwind CSS, Bootstrap, Express, MongoDB, MySQL'),
('Design','Figma, Adobe XD, Photoshop, Illustrator, Framer, Blender, Canva'),
('Development & IoT','Git, GitHub, Linux, VS Code, PyCharm, WebStorm, IntelliJ IDEA, Jupyter, Colab, Arduino, Raspberry Pi'),
('AI & collaboration','Gemini, Claude, Perplexity, Cursor, Discord, Notion, Jira')])
panel('study','Education & recognition',[
('Manipal University Jaipur','Computer Science, AI & ML  ·  Class of 2027. CGPA 8.93. Dean’s List three times in 2024 and 2025. Student Excellence Award, Feb 2025.'),
('Cloud, databases & agile','AWS Cloud Foundations, Oracle Database Foundations and Agile with Atlassian Jira on Coursera.'),
('NPTEL','Introduction to Python, Machine Learning, Design & Analysis of Algorithms, Deep Learning.'),
('Cisco Networking Academy','CCNA, Networking, Modern AI Fundamentals and Python.')])
panel('now','Current focus',[
('Building','AI applications, log analysis platforms, developer tools and brand identities.'),
('Learning','Backend architecture, distributed systems, system design, Nexus and CI/CD pipelines.'),
('Exploring','Retrieval-augmented generation with large language models and event-driven systems.')],3)
md+='''<details>
<summary><b>GitHub activity &amp; languages</b></summary>

![Contribution activity](https://github-readme-activity-graph.vercel.app/graph?username=aryannverse&bg_color=1e1c19&color=efeae3&line=9db5ff&point=9db5ff&area=true&hide_border=true)

<p align="center"><img src="https://github-readme-stats-eight-theta.vercel.app/api/top-langs/?username=aryannverse&langs_count=8&layout=compact&theme=onedark&hide_border=true" alt="Most used languages"></p>

</details>

'''
panel('contact','Let’s work together',[
('Open to roles worldwide','I’m looking for software engineering, ML engineering and data analyst roles. Reach me at aryannverse@gmail.com.'),
('Beyond the code','I also shoot photos and design visual identities. My portfolio has my photos. My Figma files still have names like final_final_v3_REAL.fig.')],url=site)
md+=links(nav)+'<p align="center"><img src="https://komarev.com/ghpvc/?username=aryannverse&style=flat-square&color=3959b7" alt="Profile views"></p>\n'
Path('README.md').write_text(md)
