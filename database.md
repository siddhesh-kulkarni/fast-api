# Database connections

The current FastAPI app does not connect to a database. Its employee records are
stored in memory and are lost when the process restarts. The settings below
describe how to configure MongoDB and Neon PostgreSQL; they do not enable either
connection in the app.

## Configure connection strings

Store connection strings in environment variables rather than committing
credentials to source control. For local development, create a `.env` file
(already ignored by Git) and keep it private:

```env
MONGODB_URI=mongodb+srv://<username>:<password>@<cluster-host>/<database>?retryWrites=true&w=majority
NEON_DATABASE_URL=postgresql://<username>:<password>@<host>/<database>?sslmode=require
```

Replace the placeholders with credentials from your database providers. Do not
paste real credentials into this document, commit them, or expose them in logs.
If a credential is accidentally exposed, rotate it in the provider dashboard.

## MongoDB

Create a MongoDB deployment and database user, then copy its connection URI
from the MongoDB provider's connection page. Set that URI as `MONGODB_URI`.
The URI above uses the standard MongoDB Atlas SRV format; use the URI supplied
by your provider if it differs.

Python applications commonly connect with PyMongo:

```python
import os
from pymongo import MongoClient

client = MongoClient(os.environ["MONGODB_URI"])
database = client["<database>"]
```

Install the driver with `python -m pip install pymongo` if using this example.

## Neon PostgreSQL

Neon provides managed PostgreSQL databases. In the Neon project dashboard, open
the **Connect** dialog, select the desired database and role, and copy its
connection string. Set that string as `NEON_DATABASE_URL`. Keep
`sslmode=require` in the URL to require an encrypted connection. Neon may offer
pooled and direct connection strings; use the pooled string for typical
application traffic and the direct string for tasks that require a direct
database connection.

Python applications commonly connect with Psycopg 3:

```python
import os
import psycopg

connection = psycopg.connect(os.environ["NEON_DATABASE_URL"])
```

Install the driver with `python -m pip install "psycopg[binary]"` if using this
example.

## Environment variables

The examples use environment variables directly. Ensure they are set in the
environment where the application runs. If using a local `.env` file, load it
with a package such as `python-dotenv`; FastAPI does not load `.env` files
automatically.
