#Import the random module
import random

#Create Subjects
subjects = [
    "Dipu",
    "Siyam",
    "Sinthia",
    "Rifat",
    "Anik",
    "Tanvir",
    "Sumaiya",
    "Faisal",
    "Sakib",
    "Mim",
    "Nabil",
    "Adiba",
    "Joy",
    "Shuvo",
    "Rahul",
    "Farhan",
    "Tisha",
    "Emon",
    "Zihad",
    "Labib",
    "Nusrat",
    "Rakib",
    "Arifa",
    "Sami",
    "Munna",
    "Mahfuz",
    "Sadiya",
    "Arif",
    "Shahin",
    "Fahim",
]

#Now make actionas 
actions = [
    "is dancing Jamal Kudu",
    "is fighting with a cat",
    "is bathing in Kacchi",
    "is proposing to a PC",
    "is crying for marks",
    "is sleeping in class",
    "is singing Lungi Dance",
    "is acting like a Sigma",
    "is hacking NASA with HTML",
    "is selling their laptop",
    "is talking to a wall",
    "is eating a mousepad",
    "is dating ChatGPT",
    "is doing 100 pushups",
    "is wearing a saree",
    "is shouting 'Moye Moye'",
    "is chasing a cockroach",
    "is begging for a treat",
    "is drinking 10 teas",
    "is playing Ludo alone",
    "is stealing a fan",
    "is acting like a robot",
    "is jumping for joy",
    "is reading a blank book",
    "is hugging a tree",
    "is washing a keyboard",
    "is making a TikTok",
    "is searching for a brain",
    "is running from exams",
    "is becoming a Baba",
]

#places/ objects
places_or_things = [
    "at BM College",
    "on a Launch roof",
    "in Kirtankhola river",
    "at Nathullabad bus stand",
    "inside a tea stall",
    "at Bells Park",
    "on Taltali bridge",
    "at Sadar Road",
    "in the CSE Lab",
    "at Gutia Mosque",
    "at Planet Park",
    "in a dark cabin",
    "at Choumatha",
    "in the Exam Hall",
    "at Jail Khana Moer",
    "inside a Rickshaw",
    "at Amtala Moer",
    "on a floating boat",
    "at C&B Road",
    "in the Canteen",
    "at the Library gate",
    "on a rooftop",
    "at the Hospital road",
    "inside a VIP cabin",
    "at Ruptali bridge",
    "in a muddy field",
    "at the Principal's room",
    "on a bicycle",
    "at a wedding party",
    "near the DC Lake",
]

#Start the headline generation loop 
while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    place_or_thing = random.choice(places_or_things)

    headline = f"Breaking News: {subject} {action} {place_or_thing}"
    print("\n" + headline)

    user_input = input("\nDo you want another headline? (yes/no)").strip().lower()
    if user_input == "no":
        break

#Print a goodbuy message
print("\nThank you for using the Fake News Headline Generator. Have Fun!")