"""Three tools for the helpdesk: the Python functions, and the text that the AI reads about them."""
import json
from pathlib import Path

TEAMS = ["Hardware", "Software", "Network", "Access"]
new_tickets = []  # new tickets stay in memory, so you can test again and again
broken = False    # True: the stock system doesn't answer


def get_ticket(number):
    tickets = json.loads(Path("tickets.json").read_text(encoding="utf-8"))
    if number not in tickets:
        raise ValueError(f"There is no ticket {number}. Ticket numbers look like T-104. Ask the user for the right number.")
    return tickets[number]


def check_stock(item):
    if broken:
        raise TimeoutError("The stock system doesn't answer. The number is unknown now. Tell the user to try again later.")
    stock = json.loads(Path("stock.json").read_text(encoding="utf-8"))
    if item not in stock:
        raise ValueError(f"Unknown item {item}. Known items: {', '.join(stock)}.")
    return {"item": item, "in_stock": stock[item]}


def create_ticket(title, team):
    if team not in TEAMS:
        raise ValueError(f"Unknown team {team}. Use one of: {', '.join(TEAMS)}.")
    if len(new_tickets) >= 3:
        raise ValueError("Limit reached: 3 new tickets in one chat.")
    new_tickets.append({"title": title, "team": team})
    return {"number": f"T-{200 + len(new_tickets)}", "title": title, "team": team}


FUNCTIONS = {"get_ticket": get_ticket, "check_stock": check_stock, "create_ticket": create_ticket}


def tool(name, description, **fields):
    return {"type": "function", "name": name, "description": description,
            "parameters": {"type": "object", "properties": fields, "required": list(fields)}}


text = lambda description: {"type": "string", "description": description}

GOOD = [
    tool("get_ticket", "Gets one existing ticket: title, status, team, person and next step. Use it when the user gives a ticket number.",
         number=text("The ticket number, always with T and a dash, for example T-104")),
    tool("check_stock", "Says how many pieces of an item are in stock today. Use it before you promise any equipment.",
         item=text("One item in simple English, singular, for example: mouse, headset, laptop bag")),
    tool("create_ticket", "Creates a NEW ticket. Use it only when the user reports a new problem or clearly asks for a ticket. Never use it for a question.",
         title=text("The problem in at most eight words"), team={"type": "string", "enum": TEAMS, "description": "Hardware: devices. Software: programs. Network: Wi-Fi and VPN. Access: passwords and folders."}),
]
WEAK = [
    tool("get_ticket", "Ticket tool.", number=text("number")),
    tool("check_stock", "Stock tool.", item=text("item")),
    tool("create_ticket", "Ticket tool.", title=text("title"), team=text("team")),
]
