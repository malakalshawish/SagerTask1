from django.db import models

# Create your models here.

class WeatherRecord(models.Model):
    city = models.CharField(max_length=100)
    timestamp = models.DateTimeField(auto_now_add=True)
    temperature = models.FloatField()
    feels_like = models.FloatField()
    humidity = models.IntegerField()
    wind_speed = models.FloatField()
    description = models.CharField(max_length=255)
    
    class Meta:
        db_table = 'weather_records'
        ordering = ['-timestamp']
        
    def __str__(self):
        return f"{self.city} - {self.temperature}°C at {self.timestamp}"
        