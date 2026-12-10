import customtkinter



class App(customtkinter.CTk):
   def __init__(self, fg_color: Optional[Union[str, Tuple[str, str]]] = None, **kwargs):
      super().__init__(fg_color, **kwargs)

      self.title('Greetings')
      self.geometry('300x300')

      self.entry = customtkinter.CTkEntry(self, placeholder_text='your name')
      self.entry.grid(row=0, column=0)




app= App()
app.mainloop()
