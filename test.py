import sys

from tools.tavily_tool import tavily_search
from tools.flight_tool import search_flights
from backend import run_travel_agent

sys.stdout.reconfigure(encoding="utf-8")
# res=search_flights("Plan a trip from Dhaka to Singapore for 5 days in July 2024. I want to visit Marina Bay Sands, Gardens by the Bay, and Sentosa Island. Please provide me with flight options, including departure and return dates, airlines, and prices.")
# print(res)

res=run_travel_agent("Plan a trip from Dhaka to Singapore for 5 days in July 2024. I want to visit Marina Bay Sands, Gardens by the Bay, and Sentosa Island. Please provide me with flight options, including departure and return dates, airlines, and prices.")
print(res)