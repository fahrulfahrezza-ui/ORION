from app.services.memory_service import remember, recall

remember("name", "Fahrezza")

print(recall("name"))