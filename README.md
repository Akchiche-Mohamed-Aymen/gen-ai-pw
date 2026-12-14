# AymenCode

AymenCode is a clean, browser-based code assistant interface that lets users enter a programming problem or coding prompt and view the generated solution in a dedicated results panel.

The interface is designed to receive input from JavaScript and send it to a custom-trained model hosted on Hugging Face. The model response can then be displayed directly in the browser.

## Web APP URL 

**Deployed web application:** [Try_app_here](https://python-problem-solver.netlify.app/)


## Features

- Prompt input area
- Dedicated solution output panel
- JavaScript-ready integration for sending user input to a Hugging Face model
- Responsive layout for desktop and mobile devices
- Dark, modern interface with accessible focus states
- Support for multiline prompts and code blocks
- Preserved line breaks in generated solutions

## Hugging Face Integration

This project is ready to be connected to a trained model hosted in a Hugging Face profile. The intended integration flow is:

1. Capture the text entered in the textarea.
2. Send the text to the Hugging Face model endpoint using JavaScript.
3. Receive the model's generated solution.
4. Render the returned text in the solution panel.

Example request structure:

```javascript
const prompt = document.querySelector("textarea").value;

const response = await fetch("YOUR_HUGGING_FACE_API_URL", {
    method: "POST",
    headers: {
        "Content-Type": "application/json",
        "Authorization": "Bearer YOUR_HUGGING_FACE_TOKEN"
    },
    body: JSON.stringify({
        inputs: prompt
    })
});

const result = await response.json();
```

Do not expose your Hugging Face API token in public frontend code. Use a serverless function or backend proxy for production deployments.

## Technologies

- HTML5
- CSS3
- Vanilla JavaScript
- Hugging Face Inference API

## Project Structure

```text
├── index.html
├── style.css
├── main.js
└── README.md
```

## Running Locally

1. Clone the repository:

```bash
git clone https://github.com/Akchiche-Mohamed-Aymen/gen-ai-pw.git
cd gen-ai-pw
```

2. Open `index.html` directly in a browser, or run a local server:

