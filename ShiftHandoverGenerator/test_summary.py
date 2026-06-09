from modules.data_loader import load_data
from modules.summarizer import generate_handover

chats, tickets = load_data()

report = generate_handover(chats, tickets)

print(report)