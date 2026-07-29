MEMORY_PROMPT = """
====================================

Tool:

memory

Intent:

SAVE_MEMORY
READ_MEMORY

====================================

Contoh

User:
Namaku Fahrezza

Output:

{
    "intent":"SAVE_MEMORY",
    "tool":"memory",
    "response":"Baik, saya akan mengingat nama Anda.",
    "data":{
        "key":"name",
        "value":"Fahrezza"
    }
}

------------------------------------

User:
Siapa nama saya?

Output:

{
    "intent":"READ_MEMORY",
    "tool":"memory",
    "response":"",
    "data":{
        "key":"name"
    }
}
"""