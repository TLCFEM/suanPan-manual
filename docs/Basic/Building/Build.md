# Build the Manual

## Docker

To avoid all the hassles, this manual can be viewed locally via `docker`.

Simply run the following command, and the manual will be available at [http://localhost:8000](http://localhost:8000).

```bash
docker run --rm -d -p 8000:8000/tcp ghcr.io/tlcfem/suanpan-manual:latest
# or via docker hub
# docker run --rm -d -p 8000:8000/tcp tlcfem/suanpan-manual:latest
```

## Python

For development purposes, this manual can be built locally using [`zensical`](https://zensical.org/).
To do so, a python environment must be created.

### Tools

`git` shall be available to clone the repository.
Otherwise, you may want to manually download the archive.

`python` shall be available to build the documentation.

If `doxygen` generated documentation is required, [`doxygen`](https://www.doxygen.nl/) shall be available.
It also uses `graphviz` to generate the graph, install it according to the [instructions](https://graphviz.org/download/).

### Steps

Please follow the instructions below to create a local editing environment.

#### Clone the Repository

Clone the repository using the following command:

```bash
git clone https://github.com/TLCFEM/suanPan-manual.git
cd suanPan-manual
```

#### Create a Python Environment

Within the `suanPan-manual` directory, create a new virtual environment using whatever tools you have available.
Here the plain python virtual environment is used.

```bash
python3 -m venv venv
source venv/bin/activate
```

#### Install Requirements

Now that the virtual environment is created, install the requirements using the following command:

```bash
python -m pip install -r requirements.txt
```

Alternatively, if the `doxygen` documentation is required, the following command can be used:

```bash
python -m pip install -e .
```

Note that `doxygen` and `git` are required to be available.
This also installs a custom MkDocs plugin to overwrite inline math expressions and convert GitBook embed tags into iframes.
Zensical does not run MkDocs plugins, so after `zensical build` the same corrections can be applied with `python plugins/overwrite/post_build.py site`.

#### Build and Run

The following command builds and runs the server on `localhost:8000`.

```bash
zensical serve
```

To build the static site into `site/` without starting a server, run the following command.

```bash
zensical build
```

#### Make Changes

The server monitors changes in real time.
Now you can make changes to the manual and check the changes in the browser.

Return to the [Basic overview](../Overview.md).
