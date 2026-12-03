<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img src="assets/header-light.svg" width="100%" alt="Hey, I’m Shri. I build AI agents and RAG pipelines in Pune.">
</picture>

I’m an AI engineer at Equations Work, working on **OpenWolfPack**: you message a business goal over WhatsApp, and an orchestrator agent splits it into tasks for cloud agents and human specialists.

My part is **FangCheck**, the judge that grades every one of those tasks. It assumes the work is wrong until proven right, checks it against the contract and a versioned rubric, and says PASS or FAIL. Nothing ships and nobody gets paid until it passes. It runs on separate models, credentials and memory from the agents it judges, so nobody marks their own homework. It’s live in production now and gets the verdict right about 90% of the time.

When a task fails, the findings go straight back into the agent’s context so the retry actually improves. Two strikes and a human steps in.

Before this I was at Analyttica Datalabs, building semantic search over 3,000+ videos. Vision models captioned the frames, OCR read the screen, Whisper handled the audio, and FAISS plus a cross-encoder brought search under 2 seconds with 10% better accuracy.

Short version: I like agents, retrieval, and making both of them less confidently wrong.

<br>

## Pinned and proud

### [Cerebrus](https://github.com/ShrinivasanT/Cerebrus)

Your company’s docs, answering questions in Telegram. It’s self-hosted, it cites its sources, and it only uses files the person asking is actually allowed to open. It can send emails and open GitHub issues too, but only after you hit **Approve**.

<a href="https://shrinivasant.github.io/Cerebrus/">
  <img src="https://raw.githubusercontent.com/ShrinivasanT/Cerebrus/main/docs/media/user-tour.gif" width="100%" alt="Cerebrus tour: a member signs in, checks their usage, connected accounts and the trace behind one answer">
</a>

**[Visit the site](https://shrinivasant.github.io/Cerebrus/)** · [Read the docs](https://shrinivasant.github.io/Cerebrus/guide/) · [Peek at the code](https://github.com/ShrinivasanT/Cerebrus)

<br>

## More pins

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/ShrinivasanT/Drone_security_analyst_agent">
        <picture>
          <source media="(prefers-color-scheme: dark)" srcset="assets/drone-dark.svg">
          <img src="assets/drone-light.svg" width="100%" alt="Drone Security Analyst Agent">
        </picture>
      </a>
      Llama 4 Scout looks at every frame from 49+ CCTV clips, and a LangGraph agent decides what’s worth worrying about: loitering, repeat vehicles, after-hours visitors, restricted zones. There’s an operator dashboard, plus a chatbot you can quiz about the footage.
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/ShrinivasanT/GroundTruth-AI">
        <picture>
          <source media="(prefers-color-scheme: dark)" srcset="assets/groundtruth-dark.svg">
          <img src="assets/groundtruth-light.svg" width="100%" alt="GroundTruth AI">
        </picture>
      </a>
      Six agents, 1,000+ arXiv papers, one rule: no claim without a citation. If retrieval scores drop below 0.65, it fetches fresh papers on its own. Tag <code>@review</code> or <code>@writer</code> to pull in a specialist. Cuts manual research time by 70%+.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/ShrinivasanT/OPM">
        <picture>
          <source media="(prefers-color-scheme: dark)" srcset="assets/opm-dark.svg">
          <img src="assets/opm-light.svg" width="100%" alt="Ocean Pollutant Monitor">
        </picture>
      </a>
      Sentinel-2 imagery, a U-Net for pixel-level debris maps, and a tree ensemble that calls “debris or not” on each patch with 80.5% accuracy. Fun fact: the CNN lost to plain old tree models here, and the README explains why. Oil spills and algal blooms are next.
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/ShrinivasanT/AutoML-Pipeline-selector">
        <picture>
          <source media="(prefers-color-scheme: dark)" srcset="assets/automl-dark.svg">
          <img src="assets/automl-light.svg" width="100%" alt="AutoML Pipeline Selector">
        </picture>
      </a>
      For anyone who wants a model but not a scikit-learn tutorial. Upload a CSV, pick your columns, and it cleans the data, races 6 models, and hands you the winner as a ready-to-use bundle.
    </td>
  </tr>
</table>

<br>

## Live and clickable

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://artsyducktracker.vercel.app/">
        <img src="https://api.microlink.io/?url=https%3A%2F%2Fartsyducktracker.vercel.app%2F&screenshot=true&meta=false&embed=screenshot.url&viewport.width=1280&viewport.height=800&waitForTimeout=1500" width="100%" alt="Live screenshot of the Artsy Duck tracker">
      </a>
      <b><a href="https://artsyducktracker.vercel.app/">Artsy Duck</a></b>: the order tracker for a tiny shop that hand-paints shirts and tote bags. Their tagline is “where palette meets pond,” which I will defend forever.
    </td>
    <td width="50%" valign="top">
      <a href="https://shrinivasanthevar.vercel.app/">
        <img src="https://api.microlink.io/?url=https%3A%2F%2Fshrinivasanthevar.vercel.app%2F&screenshot=true&meta=false&embed=screenshot.url&viewport.width=1280&viewport.height=800&waitForTimeout=1500" width="100%" alt="Live screenshot of Shri’s portfolio">
      </a>
      <b><a href="https://shrinivasanthevar.vercel.app/">My portfolio</a></b>: has a little chat box that answers questions about me. It’s not an LLM, and it will tell you so. These screenshots refresh on their own, so they always show the real site.
    </td>
  </tr>
</table>

<br>

## The smaller stuff

- **[Mental Health on Twitter](https://mentalhealthtwitter.streamlit.app/)**: sentiment analysis plus a filter that tells real distress apart from news headlines. Live on Streamlit, so poke it if it’s asleep.
- **[Law PDF Q&A](https://github.com/ShrinivasanT/law_pdf_extracter)**: reads 200 PDFs and answers every question in under 30 seconds. Groq does the heavy lifting.
- **[Neural network from scratch](https://github.com/ShrinivasanT/NN-from-Scratch-using-MNIST)**: MNIST with nothing but NumPy and stubbornness. No TensorFlow, no PyTorch.
- **[Alzheimer’s detection from MRIs](https://github.com/ShrinivasanT/Alzheimers-Detection-using-MRIs)**: a CNN that sorts brain scans into four stages.
- **[CIFAR-10 classifier](https://github.com/ShrinivasanT/Object-Detection-in-DL)**: planes, cats, frogs and trucks, sorted by a CNN.
- **[COVID-19 dashboard](https://public.tableau.com/shared/4ZG52ZHSB?:display_count=n&:origin=viz_share_link)**: built in Tableau back when everyone was refreshing case counts.
- **[KBC quiz game](https://github.com/ShrinivasanT/Kon-Banega-Crorepati-Game)**: Kaun Banega Crorepati in your terminal, with a 15 second timer. One of my first repos, so be nice.

<br>

## What I reach for

**Agents:** LangGraph, LangChain, LLM-as-a-Judge, eval loops, tool calling, MCP<br>
**Retrieval:** Milvus, FAISS, pgvector, FastEmbed, Docling, cross-encoder re-ranking<br>
**Models:** OpenAI, Anthropic, Groq, vision-language models, Whisper, OCR, fine-tuning with Unsloth and Hugging Face<br>
**Shipping it:** Python, SQL, JavaScript, FastAPI, React, PostgreSQL, Docker, pytest, AWS

## Paperwork

**B.E. in Computer Science**, Savitribai Phule Pune University, 2022 to 2026. CGPA 8.22.<br>
Certified by AWS (Fundamentals of ML and AI) and IBM (Enterprise Data Science in Practice).

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/ShrinivasanT/ShrinivasanT/output/snake-dark.svg">
  <img src="https://raw.githubusercontent.com/ShrinivasanT/ShrinivasanT/output/snake-light.svg" width="100%" alt="A snake eating my GitHub contribution graph">
</picture>

<p align="center"><sub>That snake is eating my contribution graph. It gets a fresh meal every day.</sub></p>

<br>

## Say hi

Want to talk agents, evals, or why your RAG keeps making things up? I’m around.

[Portfolio](https://shrinivasanthevar.vercel.app/) · [Email](mailto:shrinivasanthevar@gmail.com) · [LinkedIn](https://www.linkedin.com/in/shrinivasan-thevar-428108295/) · [Instagram](https://www.instagram.com/shrinivasan_._thevar/)
