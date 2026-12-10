# Puzzle #198

- author: Andrei N
- date: 2026-09-28
- msg_id: 01M3M1VGHNPT1FHYK9N6N7ZY65

Puzzle me this #198: Today you are challenged to build a Smart Delivery Route Planner. Your goal is to take a list of customer deliveries and calculate an efficient route for a driver instead of simply visiting them in the order they were entered.

You must:
- Build an interactive map
- Allow the user to add multiple delivery locations
- Display every delivery as a marker on the map
- Allow deliveries to be reordered manually
- Calculate the distance between every delivery location
- Build your own route optimisation algorithm
- Calculate an efficient order for visiting all stops
- Display the calculated route on the map
- Show total route distance
- Show estimated driving time
- Number each stop in delivery order
- Allow individual stops to have a delivery priority
- Support delivery time windows such as 09:00-11:00
- Penalise routes that arrive outside a customer's time window
- Allow a maximum vehicle capacity to be entered
- Give every delivery a weight or number of packages
- Prevent the route from exceeding vehicle capacity
- Let the user lock specific stops so the optimiser cannot move them
- Compare the original route against the optimised route
- Show distance and time saved
- Allow the user to drag a stop into another position and recalculate the route
- Display a clear itinerary showing each stop in order

Here's your clue: Finding the nearest delivery from the current location repeatedly might look intelligent, but it does not guarantee the best overall route. Think about the entire journey, experiment with different combinations, and create a scoring system for distance, priority, capacity, and time windows.
