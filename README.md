AI Resume Evaluator
This is a small project I built just for fun and to experiment with AI. The idea is simple: upload your resume, and get feedback on it using AI. 

What it does

Lets you upload your resume (PDF or TXT).

Optionally enter the job role you’re applying for.

Sends your resume to an AI (using OpenAI API) with a custom prompt that asks it to review your CV.

Gives feedback on things like formatting, clarity, achievements, skills, and overall impression.

You can download the AI’s feedback as a txt for later reference.

How to run

Initialize your project and install dependencies:

    uv init .

    uv add streamlit openai PyPDF2 python-dotenv

    Get an OpenAI API key and create a .env file in the project folder. Add the following line to it: OPENAI_API_KEY=your_api_key_here

Then to run: 

    uv run streamlit run main.py

Inspired by: Parts of this project were inspired by Tech With Tim YouTube channel.

