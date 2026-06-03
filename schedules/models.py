from django.db import models


class Schedule(models.Model):
    date = models.DateField()
    starting_time = models.TimeField()
    ending_time = models.TimeField()
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.date} | {str(self.starting_time)} – {str(self.ending_time)}"

    class Meta:
        verbose_name = 'Schedule'
        verbose_name_plural = 'Schedules'
        ordering = ['date', 'starting_time']
