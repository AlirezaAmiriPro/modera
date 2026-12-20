# Modera

A bilingual medical scheduling demo for patients, doctors, reception and technical teams. English opens left to right by default. Choose **FA** for Persian and **EN** to switch back.

[Download the complete project](https://github.com/AlirezaAmiriPro/modera/releases/download/v0.2.0/Modera-v0.2.0.zip) · [Watch the English walkthrough](Modera-English.mp4) · [English captions](Modera-English.srt) · [Architecture](Architecture.pdf)

## Explore the panels

Download an HTML file and open it locally for a visual preview. The full release includes the modular client, assets, n8n workflow, PostgreSQL schema, test fixtures and English documentation in HTML and PDF.

| Role | Preview | Guide |
| --- | --- | --- |
| Patient · Emma Brooks | [Patient.html](Patient.html) | [Patient guide](Modera-Patient-Guide.pdf) |
| Doctor · Dr. Maya Chen | [Doctor.html](Doctor.html) | [Doctor guide](Modera-Doctor-Guide.pdf) |
| Reception | [Reception.html](Reception.html) | [Reception guide](Modera-Reception-Guide.pdf) |
| Technical team | [Technical.html](Technical.html) | [Technical guide](Modera-Technical-Guide.pdf) |

## Connect the backend

Extract the complete project from [Releases](https://github.com/AlirezaAmiriPro/modera/releases/tag/v0.2.0). Follow the [development guide](Development.md) to configure PostgreSQL and n8n, bind model and bot credentials, and rebuild the standalone files. Live booking and messaging require a configured test backend.

From the extracted project directory, run the local regression suite with Node.js.

```sh
node backend/flow/test.cjs
```

All names and health records are fictional. Account switching is for demonstration only. Use an isolated environment and synthetic data.
