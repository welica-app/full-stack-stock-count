# Fix a stock count service

A food pantry's stock service tells the pantry coordinator how many units of each item are left, and its count for rolled oats looks wrong. Your job is to find out why, fix the count, and add a test that fails if the same fault comes back.

## The files

| File | What it holds |
|---|---|
| `stock_service.py` | A small web service that runs on your own computer. `stock_reply()` reads a request, calls the count query and returns a status and a reply. The service sends that reply as JSON. |
| `stock_counts.py` | `open_database()` builds a database in memory from the data file. `find_stock()` holds the count query and returns a stock record, or `None` if the item is not found. |
| `stock_fixtures.sql` | The data: five pantry items, six receipt rows and five movement rows. Each row has a fixed id, so you can name the exact rows in your note. |
| `request_stock.py` | Sends a request to the running service, then prints the status and the reply. |
| `inspect_stock.py` | Prints the receipt and movement rows for one item code, with their ids and units. It uses its own copy of the data, so the service can be stopped. Its two small queries show how to select rows for one item code. |
| `test_stock_service.py` | Four existing checks: health, a count with no movements, an unknown item and a missing code. The tests in `StockReplyTests` show how to set up a database, call `stock_reply()` and check the fields of the reply. |
| `review_note.md` | Blank headings for your note: the request, the source rows, the original reply, the cause, the change, its scope, and the test results before and after. |

## How to start

You need Python 3, a text editor and a terminal. You need an internet connection only to download these files, and to download Python 3 if it is not installed. After that, nothing needs a connection. You do not need an account or Git.

The commands below are for the terminal on a Mac or a Linux computer. On Windows, where you see `python3`, type `py` in its place. In Command Prompt, write double quote marks where the commands show single ones. Command Prompt passes single quote marks on as part of the path, so `request_stock.py` refuses the path and sends no request.

1. Check that Python 3 is installed. Open a terminal and type `python3 --version`. You need Python 3.9 or later. The starter was checked on Python 3.9.6. Look at the number after "Python 3.". If it is 9 or more, as in Python 3.9.6 or Python 3.12.1, you are ready. If it is lower, or the command is not found, download the newest Python 3 from python.org and install it. It is free and needs no account. Then open a new terminal and type `python3 --version` again. On Windows, try `py --version` before you download anything.
2. Open a terminal in the folder that holds `stock_service.py` and `stock_fixtures.sql`.
3. Start the service:
   ```text
   python3 -B stock_service.py
   ```
   It prints `Stock service: http://127.0.0.1:8768`. Leave this terminal running.
4. Open a second terminal in the same folder and run these commands one at a time:
   ```text
   python3 -B request_stock.py '/health'
   python3 -B request_stock.py '/stock?item=OATS'
   python3 -B inspect_stock.py OATS
   python3 -B -m unittest -v
   ```
5. If port 8768 is already in use, start the service with `python3 -B stock_service.py --port 8778`, and add `--port 8778` to every `request_stock.py` command.
6. Press Ctrl+C in the first terminal to stop the service. After each change to `stock_counts.py`, stop the service and start it again before you send another request.

The other item codes are `BEANS`, `TEA`, `RICE` and `SALT`. Each run builds the database again from `stock_fixtures.sql`, so the data is always the same.
