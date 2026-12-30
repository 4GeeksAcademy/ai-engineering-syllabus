# Secrets and data

1. **The settings are read only in `config.py`.** A new one is added to `REQUIRED`, to `Settings` and to `.env.example`, without its value.
   Comes from: `config.py`. Check: there is no `os.getenv` or `os.environ` in another module.
2. **The log never has the text of a ticket.** Only the ID, the version, the model, the tokens, the cost and the result.
   Comes from: `call_log.py`, `log_call`. Check: the fields of each call to `log_call`.
3. **The key has `repr=False`.** A new secret in `Settings` has it too, so it doesn't appear when somebody prints the settings.
   Comes from: `config.py`, `api_key`. Check: the new field.
