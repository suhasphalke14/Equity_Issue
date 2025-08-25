from nsepython import nse_events

try:
    events = nse_events()
    print(events)
except Exception as e:
    print(e)
