# Security and privacy

Please use GitHub's private vulnerability reporting feature for this repository. Include the release, platform and a minimal synthetic reproduction. Do not post secrets or personal records. Fixes target the current release.

## Trust boundaries

- Static Pages loads same-origin files. Search input stays in the page. The site host still receives normal HTTP requests. External source links navigate to third parties.
- The Python CLI uses only the shipped snapshot unless you explicitly run the ingestion or model download command. A pinned size and SHA-256 check protects the expected GGUF identity. Keep the inference runtime up to date in an isolated environment. Do not load arbitrary model files.
- The local model sees calculated facts and approved text. It cannot choose commands, network addresses or tool names. Grammar-constrained output is rechecked against allowed strings. Fallback text is labeled.
- MCP accepts bounded selectors and short questions over stdio. A client may forward results to its own model provider. Never expose the process as an unauthenticated web service.
- The intent classifier can pick the wrong topic. A plausible answer is not proof of correct routing. Check the indicator, date, geography and source before relying on a comparison.
