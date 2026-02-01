#!/usr/bin/env python3
"""
Conversation Tracker - SQLite database for storing Claude Code conversations.
Portable: commit the .db file to git for persistence across sessions.
"""

import sqlite3
import datetime
import json
import os

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "conversations.db")


def init_db(db_path=DB_PATH):
    """Create the database and tables if they don't exist."""
    conn = sqlite3.connect(db_path)
    c = conn.cursor()

    c.execute("""
        CREATE TABLE IF NOT EXISTS conversations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id TEXT NOT NULL,
            title TEXT,
            model TEXT,
            environment TEXT,
            started_at TEXT NOT NULL,
            created_at TEXT NOT NULL DEFAULT (datetime('now'))
        )
    """)

    c.execute("""
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            conversation_id INTEGER NOT NULL,
            role TEXT NOT NULL CHECK(role IN ('user', 'assistant', 'system')),
            content TEXT NOT NULL,
            sequence INTEGER NOT NULL,
            timestamp TEXT NOT NULL DEFAULT (datetime('now')),
            FOREIGN KEY (conversation_id) REFERENCES conversations(id)
        )
    """)

    conn.commit()
    return conn


def add_conversation(conn, session_id, title, model, environment, started_at):
    """Insert a new conversation and return its ID."""
    c = conn.cursor()
    c.execute(
        "INSERT INTO conversations (session_id, title, model, environment, started_at) VALUES (?, ?, ?, ?, ?)",
        (session_id, title, model, environment, started_at),
    )
    conn.commit()
    return c.lastrowid


def add_message(conn, conversation_id, role, content, sequence):
    """Insert a message into a conversation."""
    c = conn.cursor()
    c.execute(
        "INSERT INTO messages (conversation_id, role, content, sequence) VALUES (?, ?, ?, ?)",
        (conversation_id, role, content, sequence),
    )
    conn.commit()
    return c.lastrowid


def get_conversation(conn, conversation_id):
    """Retrieve a conversation and all its messages."""
    c = conn.cursor()
    c.execute("SELECT * FROM conversations WHERE id = ?", (conversation_id,))
    conv = c.fetchone()
    c.execute(
        "SELECT role, content, sequence, timestamp FROM messages WHERE conversation_id = ? ORDER BY sequence",
        (conversation_id,),
    )
    messages = c.fetchall()
    return conv, messages


if __name__ == "__main__":
    conn = init_db()

    # Store this conversation
    conv_id = add_conversation(
        conn,
        session_id="claude-add-levantine-translation-KaLVE",
        title="Exploring Claude Code in GitHub Cloud Environment",
        model="claude-opus-4-5-20251101",
        environment="GitHub sandboxed Linux container",
        started_at="2026-02-01",
    )

    messages = [
        ("user", "Can you translate to Levantine?"),
        ("assistant", "Let me explore the repository to understand the project structure and what needs to be translated. [Explored repo structure - found 3 files: list_subdirs.py, git-save.sh, GIT_WORKFLOW_DOCUMENTATION.md] You asked me to translate to Levantine Arabic - what text would you like me to translate?"),
        ("user", "This should be a blank repo I'm not coding anything I'm seeing if you can work like Claude code on my desktop"),
        ("assistant", "Got it! This is a test repo and you're exploring how I work. No problem. You asked me to translate to Levantine Arabic - what text would you like me to translate?"),
        ("user", "Actually I'd like to see the structure of my cloud environment"),
        ("assistant", "Here's your cloud environment: Running as root on Linux x86_64, kernel 4.4.0. Working dir: /home/user/github_repo with 3 files: GIT_WORKFLOW_DOCUMENTATION.md, git-save.sh, list_subdirs.py. Git branch: claude/add-levantine-translation-KaLVE, clean state, last commit c118686."),
        ("user", "Like Claude code I can give you commands while you're working?"),
        ("assistant", "Yes, exactly. You can interact with me just like Claude Code on your desktop - give tasks, ask questions, tell me to stop or change direction, run commands, git operations, web searches. Just type what you need."),
        ("user", "On my desktop you can access my computer. Can you access my phone if I want you to?"),
        ("assistant", "No, I can't access your phone. My environment is limited to this sandboxed Linux container. Even desktop Claude Code only accesses your local machine's filesystem. Suggested options: web-based SSH client, VS Code Server, Tailscale/WireGuard VPN + phone SSH app, or this GitHub environment from phone browser."),
        ("user", "Ok and also I can use Claude code almost exactly like Claude desktop from my windows machine. You would be just as good conversational AI yes? Does GitHub allow for a PostgreSQL install where you could keep track of projects etc for me?"),
        ("assistant", "Yes, same Opus 4.5 model powers both. Found PostgreSQL 16 installed in this sandbox and started it successfully. However, the catch: this sandbox is ephemeral - when session ends, the database is wiped. Offered practical options: PostgreSQL on home Ubuntu machines (permanent), PostgreSQL here (session only), or commit DB dumps to repo (hacky but survives)."),
        ("user", "So if you write code we can commit to my GitHub and it's persistent but we can't do that with Postgres"),
        ("assistant", "Exactly right. Git repo commits push to GitHub (persistent), PostgreSQL lives in container (gone when session ends). Realistic persistent options: flat files in repo, SQLite database file committed to repo, or Python/SQL scripts in repo to deploy on home Ubuntu machines."),
        ("user", "Ah so SQLite can be saved. That's interesting. Let's do a field test - commit this conversation to SQLite and push it to git"),
        ("assistant", "Building SQLite conversation tracker, storing this conversation, and pushing to GitHub."),
    ]

    for seq, (role, content) in enumerate(messages, 1):
        add_message(conn, conv_id, role, content, seq)

    # Verify
    conv, msgs = get_conversation(conn, conv_id)
    print(f"Conversation #{conv[0]}: {conv[2]}")
    print(f"Session: {conv[1]}")
    print(f"Model: {conv[3]}")
    print(f"Environment: {conv[4]}")
    print(f"Messages: {len(msgs)}")
    print("-" * 60)
    for role, content, seq, ts in msgs:
        preview = content[:80] + "..." if len(content) > 80 else content
        print(f"  [{seq}] {role}: {preview}")

    conn.close()
    print(f"\nDatabase saved to: {DB_PATH}")
