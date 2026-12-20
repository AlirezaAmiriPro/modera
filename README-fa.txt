# Modera development guide

## Scope

The four standalone panels and the modular site in `dist/` share the same interface code. The panels start as Emma Brooks (11), Dr. Maya Chen (1), the technical lead (91) and reception (92). These are demo selectors. Never use real patient information or expose these endpoints as authenticated services.

## Configure an isolated environment

1. Set up a disposable PostgreSQL database with a role that can create the modera_demo schema. Back up any existing demo data before upgrading. Keep passwords in n8n credentials.
2. Import `backend/Modera-n8n.json` into n8n as an inactive workflow. Bind the PostgreSQL nodes to the same database. Run **Install demo** once. Alternatively, execute `psql -v ON_ERROR_STOP=1 -d YOUR_DB -f backend/demo.sql` once against a fresh database. Do not run both seed paths.
3. For an existing installation of the same schema, `backend/rename-demo.sql` updates only profiles whose ID and original fictional name both match. It leaves existing messages, drafts, notes and appointment IDs intact. Use a new chat for the new roster. The migration is unnecessary on a fresh install.
4. Bind the OpenAI-compatible credential in GapGPT and the two evaluation nodes. Use separate credentials for the two Bale output nodes, with https://tapi.bale.ai as the API base. Replace all three placeholder webhook paths with different unpredictable values. Limit allowed origins to the test client. Activate in a controlled environment and map each bot webhook to the corresponding Bale trigger. Do not commit provider tokens.
5. In a private working copy replace YOUR_N8N_WEBHOOK_URL in dist/app.js with the production URL of the Modera trigger. Run `python build.py` from the extracted Modera directory. This embeds the source scripts, fonts, icons and images into the four role files. Keep configured builds private. To test the modular client, run `python -m http.server 8000 --bind 127.0.0.1 --directory dist` and open http://127.0.0.1:8000/.
6. Open Patient.html and check that availability loads. Make a fictional booking, confirm its appearance in Doctor.html, review the queue in Reception.html and inspect activity in Technical.html. Cancel the sample booking to reopen the time.

## Language and scheduling

The default is English with left-to-right layout. Select FA or EN in the header. Browser storage remembers the selection where supported. The query options ?lang=en and ?lang=fa take precedence. Switching reloads the panel, so submit edits first. User-authored messages stay in their original language. Both modes use Asia/Tehran, the same IDs and weekly shifts. Each shift starts at the first hour and excludes its ending hour. The fourteen-day range starts today. Slots are thirty minutes long.

## Data and assistant

The core tables are people, visits and events. Channels and receipts support bot pairing and deduplication. The database functions run, web, identify and dispatch implement action handling, account pairing and commit checks. The draft on the latest conversation event stores symptoms, onset, visit goal, profile details and proposed slot. Reset starts a fresh draft. History is still retained. A conflicting draft is rejected rather than overwritten.

The prompt requests structured JSON with a tool name and fields. The decision code interprets the response, checks the schedule and requires user confirmation before requesting an effect. Provider-native tool execution is not required. The model can misunderstand a message. The urgent-message check is a limited demonstration, not clinical triage. The reception queue records simulated events, not verified delivery.

## Messaging

Pair a demo user through Account → Connect to Bale. Use a private chat and the code within five minutes. Patient commands include doctors, visits, slots 1 0, book 1 0 10:30 and move 12 1 2 10:30. Doctor commands include patients, record 17, schedule 0, block 1 10:30 and reopen 1 10:30. Replace sample IDs and times. Day offsets range from 0 to 13. Review any proposed change before confirming. Send /reset to clear the working draft and /logout to unlink. Original Persian commands remain supported.

## Checks and limitations

Run `node backend/flow/test.cjs` with a modern Node.js runtime. Tests use synthetic inputs and mocked intent extraction. They do not contact PostgreSQL, the model provider or Bale. The workflow export embeds code, so update it alongside changes under backend/flow. The optional Evaluate models trigger uses billable API calls. The saved results are a historical Persian baseline.

Production authentication, permissions, privacy controls, verified notifications, payments, insurance and clinical escalation are outside this demo. Preserve the font and Lucide licenses under dist. The English narration uses Piper en_US-lessac-medium. See the [model card](https://huggingface.co/rhasspy/piper-voices/blob/main/en/en_US/lessac/medium/MODEL_CARD) for attribution and source terms.
