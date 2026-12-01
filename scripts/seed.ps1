Write-Host "Seeding database and importing knowledge base..."
python scripts/import_knowledge.py
python scripts/seed_database.py
Write-Host "Knowledge base imported and database seeded successfully."
