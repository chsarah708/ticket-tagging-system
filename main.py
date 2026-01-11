# main.py
# Main entry point for the ticket tagging system

from ticket_tagger import auto_tag_ticket

# --- Test it! ---
if __name__ == "__main__":
    test_ticket = "I haven't received my order confirmation email."
    auto_tag_ticket(test_ticket)