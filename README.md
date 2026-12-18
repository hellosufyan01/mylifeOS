# MyLife OS — Phase 2

A private local Flask dashboard for daily priorities, habits and quick expenses. Phase 2 stores them in `database.db`, a SQLite database kept on your computer.

## Run it on Windows

1. Open this folder in VS Code.
2. In the integrated PowerShell terminal, create and activate a virtual environment:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

3. Install the dependency and start the app:

   ```powershell
   python -m pip install -r requirements.txt
   python app.py
   ```

4. Visit [http://127.0.0.1:5000](http://127.0.0.1:5000).

## Phone testing on the same Wi-Fi

Run `ipconfig` and find your laptop's IPv4 address (for example `192.168.1.20`). With the app running, open `http://192.168.1.20:5000` on the phone. Only do this on a trusted private network; Windows Firewall may ask to permit Python on **Private** networks—do not enable Public networks.

## Files

- `app.py` — Flask routes, database models, and persistent dashboard logic.
- `templates/` — HTML layout and dashboard page.
- `static/css/style.css` — responsive premium dark interface.
- `static/js/dashboard.js` — browser interactions and API calls.

## Your local data

`database.db` is created automatically on first run. Keep it private: it contains your records. Copy it to a safe local folder before experimenting with future database changes. It is already excluded from Git.

If PowerShell blocks activation, run `Set-ExecutionPolicy -Scope Process Bypass` for that terminal only, then activate again.
