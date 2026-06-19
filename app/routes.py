from flask import (
    Blueprint, render_template, request,
    redirect, url_for, flash, current_app
)

from app.utils import save_uploaded_file, cleanup_file
from app.extractor import extract_text_from_pdf
from app.matcher import calculate_match

main = Blueprint('main', __name__)


@main.route('/')
def index():
    return render_template('index.html')


@main.route('/analyze', methods=['POST'])
def analyze():
    """
    Receives the uploaded PDF and job description,
    runs the full matching pipeline, returns the results page.
    """
    file_path = None
    try:
        if 'resume' not in request.files:
            flash('Please upload a resume PDF.', 'error')
            return redirect(url_for('main.index'))

        file = request.files['resume']
        jd_text = request.form.get('job_description', '').strip()

        if not jd_text:
            flash('Please paste the job description.', 'error')
            return redirect(url_for('main.index'))

        file_path = save_uploaded_file(
            file,
            current_app.config['UPLOAD_FOLDER'],
            current_app.config['ALLOWED_EXTENSIONS']
        )

        resume_text = extract_text_from_pdf(file_path)

        results = calculate_match(
            resume_text,
            jd_text,
            current_app.config.get('SKILLS_FILE')
        )

        return render_template('result.html', results=results)

    except ValueError as e:
        flash(str(e), 'error')
        return redirect(url_for('main.index'))

    except Exception as e:
        flash(f'Unexpected error: {str(e)}', 'error')
        return redirect(url_for('main.index'))

    finally:
        cleanup_file(file_path)
