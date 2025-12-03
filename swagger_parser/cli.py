#!/usr/bin/env python3
"""
Command line interface for the swagger parser.
"""

import sys
import asyncio
from pathlib import Path
from typing import Optional
import click

from .core import Generator, GenerationConfig
from .asyncio import async_generate
from .config.manager import config_manager
from .logging import get_logger, performance_monitor
from .exceptions import SwaggerParseError, GenerationError

logger = get_logger(__name__)


@click.group(context_settings={'help_option_names': ['-h', '--help']})
@click.version_option(version="2.0.0")
@click.option(
    '--verbose', '-v',
    is_flag=True,
    help='Enable verbose logging'
)
@click.option(
    '--config',
    type=click.Path(exists=True),
    help='Configuration file path'
)
@click.option(
    '--env-file',
    type=click.Path(exists=True),
    help='Environment file path'
)
@click.pass_context
def cli(ctx, verbose, config, env_file):
    """Swagger/OpenAPI Parser and Code Generator

    Generate Python models and test cases from OpenAPI specifications.

    Examples:

        # Generate models only
        swagger-parser generate models api.json -o output/

        # Generate tests only
        swagger-parser generate tests api.json -o output/

        # Generate both models and tests
        swagger-parser generate all api.json

        # Use async processing
        swagger-parser generate all api.json --async
    """
    # Store configuration in context
    ctx.ensure_object(dict)
    ctx.obj['verbose'] = verbose
    ctx.obj['config'] = config
    ctx.obj['env_file'] = env_file

    # Setup logging
    if verbose:
        from .logging.config import setup_logging
        setup_logging(level="DEBUG", format_type="console")

    # Setup configuration
    if config or env_file:
        global config_manager
        from .config.manager import ConfigManager
        config_manager = ConfigManager(config, env_file)


@cli.group()
@click.pass_context
def generate(ctx):
    """Generate code from OpenAPI specifications."""
    pass


@generate.command('models')
@click.argument('input_source', type=click.Path(exists=True))
@click.option(
    '--output', '-o',
    type=click.Path(),
    default='generated/models',
    help='Output directory for models'
)
@click.option(
    '--filename',
    default='schema_models.py',
    help='Output filename for models'
)
@click.option(
    '--async/--sync',
    default=False,
    help='Use asynchronous processing'
)
@click.option(
    '--validate/--no-validate',
    default=True,
    help='Validate input specification'
)
@click.pass_context
def generate_models(ctx, input_source, output, filename, async, validate):
    """Generate Pydantic models from OpenAPI specification."""
    try:
        output_path = Path(output) / filename

        config = GenerationConfig(
            input_source=input_source,
            target="models",
            models_output_file=str(output_path),
            include_models=True,
            include_tests=False
        )

        generator = Generator(ctx.parent.obj['config'], ctx.parent.obj['env_file'])

        with performance_monitor.monitor("generate_models"):
            result = generator.generate_models(input_source, str(output_path))

        _display_result(result, ctx.obj['verbose'])

    except Exception as e:
        logger.error("Model generation failed", error=str(e))
        click.echo(f"❌ Error: {e}", err=True)
        sys.exit(1)


@generate.command('tests')
@click.argument('input_source', type=click.Path(exists=True))
@click.option(
    '--output', '-o',
    type=click.Path(),
    default='generated/tests',
    help='Output directory for tests'
)
@click.option(
    '--async/--sync',
    default=False,
    help='Use asynchronous processing'
)
@click.option(
    '--validate/--no-validate',
    default=True,
    help='Validate input specification'
)
@click.pass_context
def generate_tests(ctx, input_source, output, async, validate):
    """Generate API test cases from OpenAPI specification."""
    try:
        config = GenerationConfig(
            input_source=input_source,
            target="tests",
            tests_output_dir=output,
            include_models=False,
            include_tests=True
        )

        generator = Generator(ctx.parent.obj['config'], ctx.parent.obj['env_file'])

        with performance_monitor.monitor("generate_tests"):
            result = generator.generate_tests(input_source, output)

        _display_result(result, ctx.obj['verbose'])

    except Exception as e:
        logger.error("Test generation failed", error=str(e))
        click.echo(f"❌ Error: {e}", err=True)
        sys.exit(1)


@generate.command('all')
@click.argument('input_source', type=click.Path(exists=True))
@click.option(
    '--output', '-o',
    type=click.Path(),
    default='generated',
    help='Output directory for all generated files'
)
@click.option(
    '--models-dir',
    default='models',
    help='Subdirectory for models'
)
@click.option(
    '--tests-dir',
    default='tests',
    help='Subdirectory for tests'
)
@click.option(
    '--async/--sync',
    default=False,
    help='Use asynchronous processing'
)
@click.option(
    '--validate/--no-validate',
    default=True,
    help='Validate input specification'
)
@click.pass_context
def generate_all(ctx, input_source, output, models_dir, tests_dir, async, validate):
    """Generate both models and tests from OpenAPI specification."""
    try:
        output_path = Path(output)

        config = GenerationConfig(
            input_source=input_source,
            output_dir=output_path,
            target="both",
            models_output_file=f"{models_dir}/schema_models.py",
            tests_output_dir=tests_dir
        )

        generator = Generator(ctx.parent.obj['config'], ctx.parent.obj['env_file'])

        with performance_monitor.monitor("generate_all"):
            if async:
                result = asyncio.run(async_generate(input_source, config))
            else:
                result = generator.generate_all(
                    input_source,
                    str(output_path),
                    f"{models_dir}/schema_models.py",
                    tests_dir
                )

        _display_result(result, ctx.obj['verbose'])

        # Show performance metrics if verbose
        if ctx.obj['verbose']:
            metrics = performance_monitor.get_metrics_summary()
            click.echo(f"\n📊 Performance Metrics:")
            click.echo(f"   Total time: {metrics.get('total_duration', 0):.2f}s")
            click.echo(f"   Operations: {metrics.get('total_operations', 0)}")

    except Exception as e:
        logger.error("Generation failed", error=str(e))
        click.echo(f"❌ Error: {e}", err=True)
        sys.exit(1)


@cli.command()
@click.option(
    '--format', '-f',
    type=click.Choice(['json', 'prometheus', 'dict']),
    default='dict',
    help='Output format for metrics'
)
@click.pass_context
def metrics(ctx, format):
    """Display performance metrics."""
    try:
        if format == 'json':
            import json
            metrics_data = performance_monitor.export_metrics('json')
            click.echo(metrics_data)
        elif format == 'prometheus':
            metrics_data = performance_monitor.export_metrics('prometheus')
            click.echo(metrics_data)
        else:
            metrics_data = performance_monitor.get_metrics_summary()
            click.echo("📊 Performance Metrics:")
            click.echo(f"   Total operations: {metrics_data.get('total_operations', 0)}")
            click.echo(f"   Total duration: {metrics_data.get('total_duration', 0):.2f}s")
            click.echo(f"   Average duration: {metrics_data.get('average_duration', 0):.3f}s")

            operations = metrics_data.get('operations', [])
            if operations:
                click.echo("   Recent operations:")
                for op in operations[-5:]:  # Show last 5 operations
                    click.echo(f"     - {op['name']}: {op['duration']:.3f}s")

    except Exception as e:
        click.echo(f"❌ Error retrieving metrics: {e}", err=True)
        sys.exit(1)


@cli.command()
@click.pass_context
def validate(ctx):
    """Validate configuration and environment."""
    try:
        click.echo("🔍 Validating configuration...")

        # Test configuration loading
        config = config_manager.load_config()
        click.echo("✅ Configuration loaded successfully")

        # Test imports
        from .core import Generator
        from .parsers.openapi_parser import OpenAPIParser
        from .generators.model_generator import ModelGenerator
        click.echo("✅ All modules imported successfully")

        # Test template loading
        from .plugins.template_engines import MustacheEngine
        engine = MustacheEngine()
        click.echo("✅ Template engine initialized successfully")

        click.echo("🎉 All validations passed!")

    except Exception as e:
        click.echo(f"❌ Validation failed: {e}", err=True)
        sys.exit(1)


def _display_result(result, verbose: bool = False):
    """Display generation result."""
    if result.success:
        click.echo(f"✅ Generation completed successfully in {result.execution_time:.2f}s")

        click.echo(f"📁 Generated {len(result.files_generated)} files:")
        for file_path in result.files_generated:
            click.echo(f"  - {file_path}")

        if result.warnings and verbose:
            click.echo(f"⚠️  {len(result.warnings)} warnings:")
            for warning in result.warnings:
                click.echo(f"  - {warning}")
    else:
        click.echo(f"❌ Generation failed after {result.execution_time:.2f}s")
        click.echo(f"🚨 {len(result.errors)} errors:")
        for error in result.errors:
            click.echo(f"  - {error}")


if __name__ == "__main__":
    cli()
