# Releases

The version has the form `v0.x.y`.

| Kind | When | How |
| --- | --- | --- |
| Patch, `v0.x.y` | Each Monday, if a text or the catalogue changed, and after some pull requests | The workflow "Release" runs on a schedule. A maintainer can also start it by hand |
| Minor, `v0.x.0` | At the end of a milestone | A maintainer starts the workflow "Release" with the value `minor` |

The workflow finds the next version, builds the files, writes the checksums, signs a record of the build, and makes the release. The list of changes comes from the titles and the labels of the pull requests.

## The files

| File | Content |
| --- | --- |
| `math3-classics-<version>.zip` | The repository at this version |
| `math3-classics-catalogue-<version>.json` | All works and people, with the rights code of each work and the facts behind it |
| `math3-classics-catalogue-<version>.csv` | The works as a table for a spreadsheet program |
| `SHA256SUMS` | The checksums of the other files |

PDF and EPUB files come with the first texts.

## Check a file

Each release has the file `SHA256SUMS`. To see that GitHub built a file from this repository, use this command:

```sh
gh attestation verify math3-classics-v0.1.0.zip -R tamnd/math3-classics
```
