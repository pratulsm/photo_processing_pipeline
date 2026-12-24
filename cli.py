import click
import os
from src.database.operations import create_tables, get_session, configure_directories
from src.image_processing.pipeline import process_images_part1, process_images_part2
from src.image_processing.clustering import cluster_images
from src.utils.file_manager import finalize_decisions, scan_directory

@click.group()
def cli():
    """Photo processing pipeline CLI for managing image collections."""
    pass

@cli.command()
def initdb():
    """Initialize the database with required tables."""
    click.echo("Initializing database...")
    create_tables()
    click.echo("Database initialized successfully.")

@cli.command()
@click.argument('source_dir', type=click.Path(exists=True))
@click.argument('output_dir', type=click.Path())
@click.option('--recursive/--no-recursive', default=True, help='Scan directories recursively')
def configure(source_dir, output_dir, recursive):
    """Configure source (OneDrive) and output directories for processing.
    
    SOURCE_DIR: Path to the OneDrive directory containing images
    OUTPUT_DIR: Path to store processed/rejected images
    """
    source_dir = os.path.abspath(source_dir)
    output_dir = os.path.abspath(output_dir)
    
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        click.echo(f"Created output directory: {output_dir}")
    
    click.echo(f"Configuring pipeline...")
    click.echo(f"Source directory (OneDrive): {source_dir}")
    click.echo(f"Output directory: {output_dir}")
    
    # Store configuration in database
    session = get_session()
    configure_directories(session, source_dir, output_dir)
    session.close()
    
    click.echo("Configuration saved successfully.")

@cli.command()
@click.argument('source_dir', type=click.Path(exists=True))
def scan(source_dir):
    """Scan a directory for new images and add them to the database."""
    click.echo(f"Scanning directory: {source_dir} for new images...")
    scan_directory(source_dir)
    click.echo("Scanning complete.")

@cli.command()
def process():
    """Run the full image processing pipeline."""
    click.echo("Starting image processing pipeline...")
    click.echo("Running part 1: Hashing and Quality Scoring")
    process_images_part1()
    click.echo("Part 1 complete.")
    click.echo("Running part 2: Similarity Grouping")
    process_images_part2()
    click.echo("Part 2 complete.")
    click.echo("Running clustering...\n")
    cluster_images()
    click.echo("Clustering complete.")
    click.echo("Image processing pipeline finished.")

@cli.command()
@click.argument('photo_dir')
def finalize(photo_dir):
    """Finalize the decisions and move the files."""
    click.echo(f"Finalizing decisions for photo directory: {photo_dir}")
    finalize_decisions(photo_dir)
    click.echo("Decisions finalized.")

if __name__ == '__main__':
    cli()
