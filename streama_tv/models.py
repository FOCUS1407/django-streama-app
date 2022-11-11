from django.db import models

class DateUtil(models.Model):
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    class Meta :
        abstrat = True 
class Description(models.Model):
    title 
    Description 


#class Video(models.Model):
    #title=models.CharField(max_length=50)
    #desc=models.TextField()
    #
    #created_at=models.DateTimeField(auto_now_add=True)
    #updated_at=models.DateTimeField(auto_now=True)

    #def __str__(self):
     #   return self.title
class Serie(models.Model):
    pass 
class Episode(DateUtil):
    file = models.FieldField()
    serie = models.ForeignKey(to=Serie, on _model.Cascade)


class Film(DateUtil):
    pass 



        
