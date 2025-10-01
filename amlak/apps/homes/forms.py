from django import forms



class AboutForm(forms.Form):
    name=forms.CharField(label="",widget=forms.TextInput(attrs={"class":"font-IRANYekan-Light text-sm md:text-base bg-Dark-10 h-13 sm:h-14 md:h-16 lg:h-17 px-5 rounded-lg outline-none py-6",
                                                                   "placeholder":"نام کوچک را وارد کنید "}))
    

    family=forms.CharField(label="",widget=forms.TextInput(attrs={"class":"font-IRANYekan-Light text-sm md:text-base bg-Dark-10 h-13 sm:h-14 md:h-16 lg:h-17 px-5 rounded-lg outline-none py-6",
                                                                   "placeholder":"فامیل را وارد کنید "}))
    
    
    email=forms.CharField(label="",widget=forms.TextInput(attrs={"class":"font-IRANYekan-Light text-sm md:text-base bg-Dark-10 h-13 sm:h-14 md:h-16 lg:h-17 px-5 rounded-lg outline-none py-6",
                                                                   "placeholder":"ایمیل  را وارد کنید "}))
    
    

    mobile_number=forms.CharField(label="",widget=forms.TextInput(attrs={"class":"font-IRANYekan-Light text-sm md:text-base bg-Dark-10 h-13 sm:h-14 md:h-16 lg:h-17 px-5 rounded-lg outline-none py-6",
                                                                   "placeholder":"شماره موبایل  را وارد کنید "}))
    
    
    home=forms.CharField(label="",widget=forms.TextInput(attrs={"class":"font-IRANYekan-Light text-sm md:text-base bg-Dark-10 h-13 sm:h-14 md:h-16 lg:h-17 px-5 rounded-lg outline-none py-6",
                                                                   'readonly': 'readonly'}))
    

    message=forms.CharField(label="",widget=forms.Textarea(attrs={"class":"resize-none outline-none rounded-lg p-3 font-IRANYekan-Light text-sm md:text-base h-[170px] bg-Dark-10",
                                                                   "placeholder":"پیام  را وارد کنید "}))
    











