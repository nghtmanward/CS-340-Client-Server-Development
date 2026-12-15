# CS-340 Client/Server Development: Grazioso Salvare Rescue Dog Dashboard

A full stack Python and MongoDB project that helps Grazioso Salvare, a search-and-rescue training company, find shelter dogs that fit its training profiles. Users pick a rescue type, and a data table, breed chart, and map update to show the matching dogs from the Austin Animal Center outcomes data.

## What's in This Repository

| File | Purpose |
| --- | --- |
| `ProjectTwoDashboard.ipynb` | Final dashboard code (view and controller) |
| `CRUD_Python_Module.py` | `AnimalShelter` class that handles all database access (model) |
| `CS340_Project_Two_README.docx` | Full project documentation with setup steps and screenshots |
| `Grazioso Salvare Logo.png` | Logo displayed in the dashboard header |

**Built with:** Python, MongoDB, PyMongo, Dash, Plotly, Dash Leaflet, and Jupyter

**Note:** Database credentials in the notebook are placeholders. Replace them with your own before running it.

## Portfolio Reflection

### How do you write programs that are maintainable, readable, and adaptable?

I try to give each piece of a program one job and make that job obvious to whoever reads it next, which is usually me a few weeks later. In Project One, I put all of the database work into a single class, `AnimalShelter`, with separate methods to create, read, update, and delete records. Input checks and error handling live there too. For example, update and delete refuse an empty query, so a mistake can't quietly change or wipe out the whole collection.

That paid off in Project Two. The dashboard never talks to MongoDB directly. It builds a query, hands it to `read()`, and displays what comes back. Because I had already tested the module, I could focus on the filters, chart, and map when something broke instead of wondering whether the database layer was the problem. If the connection details or the database itself ever changed, I would fix one file and leave the dashboard's filters and charts alone.

The same module could sit behind a REST API, a nightly script that imports new shelter records, or an intake form for staff. With the database and collection names passed in as settings, it could work for data that has nothing to do with animals, such as freight loads or equipment inspections.

### How do you approach a problem as a computer scientist?

I start with what the client needs to decide, then work backward to the data. Grazioso Salvare didn't really need a database. They needed to know which dogs were worth a closer look. Their requirements listed preferred breeds, sex, and age range for each rescue type, so I turned each one into a query, checked the results, and then connected those queries to the radio buttons. Working in that order meant the logic was proven before the interface depended on it.

This was different from a lot of my earlier coursework. In CS-305, I focused on securing an application, and in CS-330, I focused on building a 3D scene. Here, each milestone became the foundation for the next one, so a shortcut in the CRUD module would have followed me all the way to the dashboard. It also had a client with a specific use in mind, which meant working code wasn't enough. Someone who has never seen a MongoDB query had to be able to use it.

For future clients, I would keep the same habits: pin down the questions the data has to answer, look at the real data before designing around it, index the fields that get searched most, give each database user only the access it needs, and test every layer before building on top of it. I would also keep passwords out of the code by using environment variables or a prompt.

### What do computer scientists do, and why does it matter?

Computer scientists turn messy, real-world problems into something a system can handle reliably, so people can spend their time on the work that takes human judgment. I drive a truck for a living while I finish this degree, and I see the value of that from the user's side. When the right information is in front of you, you make a better decision. When it's buried, you lose time you don't get back.

That is what this dashboard does for Grazioso Salvare. Selecting Water Rescue narrows 10,000 shelter records to 17 candidates, and clicking on any one of them shows its location on the map. Nobody has to scroll through a spreadsheet or write a query. The software doesn't choose the dog, because a trainer still has to do that. It gets the trainer to the right dogs faster, and in search and rescue, a well-matched dog can eventually make a difference in whether someone gets found.

## Contact

Shawn Ward | [GitHub: nghtmanward](https://github.com/nghtmanward) | shawn.ward.dev@gmail.com
