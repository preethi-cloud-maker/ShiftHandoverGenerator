# Shift Handover Note Generator

## Overview

Shift Handover Note Generator is an AI-powered web application that automates operational shift handover documentation.

The system processes engineering chat logs (JSON) and ticket records (CSV), identifies duplicate incidents, summarizes operational activities, and generates a structured markdown handover report.

## Features

- JSON Chat Log Ingestion
- CSV Ticket Data Ingestion
- AI-Based Deduplication
- Multi-Source Summarization
- Agent-Based Review
- Markdown Report Generation
- Downloadable Handover Notes

## Technology Stack

### Frontend
- Streamlit

### Backend
- Python

### AI
- Ollama
- Gemma3

### Data Sources
- JSON
- CSV

## Workflow

1. Upload Chat Logs
2. Upload Ticket Records
3. Merge Data Sources
4. Analyze Incidents
5. Generate Report
6. Review Report
7. Save Markdown Output

## Output

The generated report contains:

### 1. High Priority Unresolved Fires

### 2. General System Fixes Delivered

### 3. Critical Infrastructure Monitor Watchlist

Saved as:

output/handover_note.md