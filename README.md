# Modera

Modera is a medical appointment scheduling demo with a Persian, right-to-left interface. It includes four role-specific web panels, two Bale bots, an n8n backend, and a PostgreSQL database.

## Get started

Download **Modera-v0.1.0.zip** from the [v0.1.0 release](https://github.com/AlirezaAmiriPro/modera/releases/tag/v0.1.0). The complete package contains the source code, architecture document, user guides, n8n workflow export, and PostgreSQL schema with sample data. See the [Persian setup guide](README-fa.txt) for installation details.

| Role | Standalone panel |
| --- | --- |
| Patient | [Patient.html](Patient.html) |
| Physician | [Doctor.html](Doctor.html) |
| Reception | [Reception.html](Reception.html) |
| Technical team | [Technical.html](Technical.html) |

## Run with a backend

1. Extract the release package and set up PostgreSQL and n8n as described in the setup guide.
2. Configure the database, language model, and Bale credentials in n8n.
3. Replace the placeholder webhook URL in `dist/app.js` with your n8n webhook URL and run `python build.py` from the project directory.
4. Open the panel for the role you want to explore.

## Run the regression tests

From the extracted project directory, run:

```sh
node backend/flow/test.cjs
```

The demo uses synthetic patient data and preselected demo accounts.
