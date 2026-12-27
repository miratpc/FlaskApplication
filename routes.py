from datetime import datetime, timezone

from bson import ObjectId
from bson.errors import InvalidId
from flask import abort, flash, redirect, render_template, url_for

from app import app, collection
from forms import AddBookForm, DeleteBookForm, EditBookForm
from model import Book


def get_book_or_404(book_id):
    try:
        book = collection.find_one({"_id": ObjectId(book_id)})
    except InvalidId:
        book = None
    if book is None:
        abort(404)
    return book


@app.route("/")
@app.route("/index")
def index():
    return render_template("index.html", books=list(collection.find()))


@app.route("/book/<string:book_id>")
def view(book_id):
    return render_template("view.html", book=get_book_or_404(book_id))


@app.route("/add", methods=["GET", "POST"])
def add():
    form = AddBookForm()

    if form.validate_on_submit():
        book = Book(
            isbn=form.isbn.data,
            title=form.title.data,
            year=form.year.data,
            price=form.price.data,
            page=form.page.data,
            category=form.category.data,
            coverPhoto=form.coverPhoto.data,
            publisher=form.publisher.data,
            author=form.author.data,
        )
        collection.insert_one({**book.to_dict(), "date": datetime.now(timezone.utc)})
        flash("The book was added to the database.")
        return redirect(url_for("index"))

    return render_template("add.html", form=form)


@app.route("/edit/<string:book_id>", methods=["GET", "POST"])
def edit(book_id):
    book = get_book_or_404(book_id)
    form = EditBookForm()

    if form.validate_on_submit():
        collection.update_one(
            {"_id": book["_id"]},
            {"$set": {"title": form.title.data, "date": datetime.now(timezone.utc)}},
        )
        flash("The book in the database was updated.")
        return redirect(url_for("index"))

    return render_template("edit.html", form=form, book_id=book_id, book=book)


@app.route("/delete/<string:book_id>", methods=["GET", "POST"])
def delete(book_id):
    book = get_book_or_404(book_id)
    form = DeleteBookForm()

    if form.validate_on_submit():
        collection.delete_one({"_id": book["_id"]})
        flash("The book in the database was deleted.")
        return redirect(url_for("index"))

    return render_template("delete.html", form=form, book_id=book_id, title=book["title"])
