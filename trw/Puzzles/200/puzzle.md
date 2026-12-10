# Puzzle #200

- author: Andrei N
- date: 2026-10-02
- msg_id: 01M3YMFRKJYPWNY7G0J9CCYEJ5

Puzzle me this #200: Today you are challenged to build a Smart Appointment Scheduler for a service business. Your goal is to automatically find the best appointment slot instead of simply showing every empty space in a calendar.

You must:
- Build a weekly calendar showing available and booked appointments
- Create multiple staff members
- Give each staff member different working hours
- Create multiple services with different durations
- Specify which staff members can perform each service
- Allow customers to choose a service and preferred day
- Build the scheduling algorithm yourself
- Calculate every valid appointment slot dynamically
- Prevent overlapping appointments
- Include configurable buffer time between bookings
- Account for staff breaks and unavailable periods
- Handle appointments with different durations
- Automatically assign an available staff member when the customer has no preference
- Prefer appointment times that reduce useless gaps in the staff calendar
- Avoid creating tiny gaps that cannot fit another service
- Allow appointments to be rescheduled
- Recalculate availability immediately after every change
- Handle cancellations and make the freed slot available again
- Show why a particular time was recommended
- Display staff utilisation for the day
- Store appointments locally or in a database
- Make the calendar responsive on desktop and mobile

BONUS:
- Add a waiting list for fully booked days
- Automatically offer a cancelled appointment to the first compatible person on the waiting list
- Support appointments requiring two resources at once, such as a staff member AND a treatment room
- Add an "Optimise Day" button that rearranges flexible bookings to reduce gaps

Here's your clue: An empty hour does not automatically mean an appointment can be booked there. The service duration, staff skills, working hours, breaks, buffers, existing appointments and surrounding gaps all matter. Your job is to build the algorithm that decides what is actually bookable.
