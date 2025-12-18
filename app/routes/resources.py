from flask import Blueprint, render_template, redirect, url_for, flash
from app import db
from app.models import Resource
from app.forms import ResourceForm

bp = Blueprint('resources', __name__, url_prefix='/resources')

@bp.route('/')
def list_resources():
    resources = Resource.query.all()
    return render_template('resources/list.html', resources=resources)

@bp.route('/create', methods=['GET', 'POST'])
def create():
    form = ResourceForm()
    if form.validate_on_submit():
        resource = Resource(
            name=form.name.data,
            type=form.type.data
        )
        db.session.add(resource)
        db.session.commit()
        flash('Resource added successfully.', 'success')
        return redirect(url_for('resources.list_resources'))
    return render_template('resources/form.html', form=form, title="Add Resource")

@bp.route('/<int:id>/edit', methods=['GET', 'POST'])
def edit(id):
    resource = Resource.query.get_or_404(id)
    form = ResourceForm(obj=resource)
    if form.validate_on_submit():
        resource.name = form.name.data
        resource.type = form.type.data
        db.session.commit()
        flash('Resource updated.', 'success')
        return redirect(url_for('resources.list_resources'))
    return render_template('resources/form.html', form=form, title="Edit Resource")

@bp.route('/<int:id>/delete', methods=['POST'])
def delete(id):
    resource = Resource.query.get_or_404(id)
    # Check if used in allocations? (Optional safety check)
    if resource.allocations:
        flash('Cannot delete resource because it is allocated to events.', 'danger')
        return redirect(url_for('resources.list_resources'))
        
    db.session.delete(resource)
    db.session.commit()
    flash('Resource removed.', 'info')
    return redirect(url_for('resources.list_resources'))
