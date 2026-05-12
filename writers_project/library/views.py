from django.shortcuts import render, redirect

writers_data = {
    "Hemingway": {
        "country": "USA",
        "books": {
            "The_Old_Man_and_the_Sea": {
                "title": "Старий і море",
                "year": 1952
            },
            "The_Sun_Also_Rises": {
                "title": "Фієста. І сонце сходить",
                "year": 1926
            }
        }
    },

    "Shakespeare": {
        "country": "England",
        "books": {
            "Hamlet": {
                "title": "Гамлет",
                "year": 1603
            },
            "Othello": {
                "title": "Отелло",
                "year": 1604
            }
        }
    }
}

top_books = {
    1: "Старий і море",
    2: "Гамлет",
    3: "Фієста. І сонце сходить"
}


# 1
def home(request):
    return render(request, 'library/home.html')


def books(request):
    return render(
        request,
        'library/books.html',
        {
            'books': top_books
        }
    )

# 2

def writer_detail(request, writer_name):
    if writer_name not in writers_data:
        return redirect('writers')
    writer = writers_data[writer_name]
    return render(
        request,
        'library/writer_detail.html',
        {
            'name': writer_name,
            'writer': writer
        }
    )


# 3

def book_place(request, place):
    if place not in top_books:
        return redirect('books')

    book = top_books[place]
    return render(
        request,
        'library/book_detail.html',
        {
            'place': place,
            'book': book
        }
    )


# 4

def writer_book_detail(request, writer_name, book_name):
    if writer_name not in writers_data:
        return redirect('writers')
    writer = writers_data[writer_name]
    if book_name not in writer["books"]:
        return redirect('writer_detail', writer_name=writer_name)

    book = writer["books"][book_name]
    return render(
        request,
        'library/book_detail.html',
        {
            'book': book
        }
    )

def writers(request):
    writer_name = request.GET.get('writers')
    year = request.GET.get('year')
# 5
    if writer_name and year:
        if writer_name in writers_data:

            books = []

            for key, value in writers_data[writer_name]["books"].items():

                if value["year"] == int(year):
                    books.append(value)

            if books:
                return render(
                    request,
                    'library/year_books.html',
                    {
                        'writer': writer_name,
                        'year': year,
                        'books': books
                    }
                )

            return redirect('writer_detail', writer_name=writer_name)
    return render(
        request,
        'library/writers.html',
        {
            'writers': writers_data
        }
    )
