# Doctor-Patient Interaction Summarizer (AI/ML)

## Project Overview

This project leverages **Streamlit** for the user interface and **Ollama** for large language model inference to generate accurate, concise summaries of doctor–patient interactions. The goal is to assist healthcare providers with patient assessment, monitoring, and documentation by producing structured summaries suitable for electronic health records (EHR), clinical review, and follow-up care.

---

## Features

* Streamlit-based intuitive web interface.
* Integration with **Ollama** for local LLM-powered summarization.
* Structured and narrative summaries of doctor–patient conversations.
* JSON export for EHR integration.
* On-device processing for enhanced privacy.
* Configurable summarization prompts for different clinical needs.

---

## Tech Stack

* **Frontend/UI**: Streamlit
* **Backend/Inference**: Ollama (LLM serving)
* **Language**: Python 3.9+
* **Dependencies**: Requests, Streamlit
* **Deployment**: Local machine (extendable to Docker/Cloud)

---

## How It Works

1. **Input**: User pastes a transcript or uploads a text file of a doctor–patient conversation.
2. **Processing**: Streamlit sends the input to Ollama’s local inference server.
3. **Summarization**: Ollama generates structured and/or narrative summaries.
4. **Output**: The summary is displayed in the Streamlit app, with options to download as JSON.

---

## Installation & Setup

> Requires Python 3.9+ and Ollama installed locally.

1. Clone the repository:

```bash
git clone https://github.com/your-org/doctor-patient-summarizer.git
cd doctor-patient-summarizer
```

2. Create and activate a virtual environment:

```bash
python -m venv venv
source venv/bin/activate
pip install --upgrade pip
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Ensure **Ollama** is installed and running (see [Ollama docs](https://ollama.ai)).

5. Run the Streamlit app:

```bash
streamlit run app.py
```

---

## Roadmap

* [ ] Add audio transcription support.
* [ ] Provide multiple summary templates (SOAP, Narrative, Key Findings).
* [ ] Integration with HL7 FHIR standards.
* [ ] Evaluation metrics dashboard in Streamlit.
* [ ] Deploy Docker image for easier distribution.

---

## Contributing

Contributions are welcome! To contribute:

1. Fork this repository.
2. Create a feature branch (`git checkout -b feature-name`).
3. Commit changes with clear messages.
4. Open a pull request with a description of your changes.

Ensure contributions respect privacy guidelines and do not include PHI.

---

## License

This project is licensed under the **MIT License** – see the [LICENSE](LICENSE) file for details.

---

## Author

Developed by **Vanmathi K**
B.Tech Artificial Intelligence and Data Science, RMK Engineering College

---
