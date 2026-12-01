Write-Host "Applying database migrations..."
cd backend
python -m alembic upgrade head
cd ..
Write-Host "Migrations applied successfully."
