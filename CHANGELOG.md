# Changelog

## [0.2.1](https://github.com/mage-space/mage-python/compare/v0.2.0...v0.2.1) (2026-12-08)


### Features

* sync API spec ([#32](https://github.com/mage-space/mage-python/issues/32)) ([5d8ed76](https://github.com/mage-space/mage-python/commit/5d8ed761f72f8cf06b7d7dd914ef92c25e6ec2db))

## [0.2.0](https://github.com/mage-space/mage-python/compare/v0.1.0...v0.2.0) (2026-12-04)


### ⚠ BREAKING CHANGES

* Berry, Blueberry, Kiwi and Raspberry no longer have typed configs: Mage has deprecated them. Use Lemon for video. ([#30](https://github.com/mage-space/mage-python/issues/30))

### Features

* Photoshoot (`photoshoot`): a whole set of photos of one person, pet or product from one photo, in four tiers: `photoshoot`, `photoshoot-ultra`, `photoshoot-plus` and `photoshoot-lite`. ([#30](https://github.com/mage-space/mage-python/issues/30)) ([f1be8c0](https://github.com/mage-space/mage-python/commit/f1be8c0b220de8202aafbf755c8ae23609072d73))
* Every request carries `results`: every output in order, one for most models and every photo of a photoshoot, the cover first. Each output has an `id`. ([#30](https://github.com/mage-space/mage-python/issues/30))
* A new error code, `input_unusable`: the request could not use one of its own files (gone, unreadable, or a length or shape the model refuses), and it is refunded. ([#30](https://github.com/mage-space/mage-python/issues/30))

## [0.1.0](https://github.com/mage-space/mage-python/compare/v0.0.1...v0.1.0) (2026-12-01)


### ⚠ BREAKING CHANGES

* sync API spec ([#29](https://github.com/mage-space/mage-python/issues/29))
* sync API spec ([#16](https://github.com/mage-space/mage-python/issues/16))

### Features

* sync API spec ([#14](https://github.com/mage-space/mage-python/issues/14)) ([d7f7a5e](https://github.com/mage-space/mage-python/commit/d7f7a5e52ca9a6c6cf9f88fc7dca0ccca2975d77))
* sync API spec ([#16](https://github.com/mage-space/mage-python/issues/16)) ([e020dc1](https://github.com/mage-space/mage-python/commit/e020dc1b5cd94fc2dd271e53abd85f763ce690b9))
* sync API spec ([#29](https://github.com/mage-space/mage-python/issues/29)) ([23e3774](https://github.com/mage-space/mage-python/commit/23e3774b5de8e15c026ba8f71fb58b02e7e337be))


### Bug Fixes

* generate types from OpenAPI 3.1 type lists ([#28](https://github.com/mage-space/mage-python/issues/28)) ([353663a](https://github.com/mage-space/mage-python/commit/353663a55d1543b8d1135c1ed9409504f3265244))


### Documentation

* run the upload sample on lemon ([#27](https://github.com/mage-space/mage-python/issues/27)) ([10d49f0](https://github.com/mage-space/mage-python/commit/10d49f07166f80f53d33a676b56e0a55cb19aac7))

## [0.0.1](https://github.com/mage-space/mage-python/compare/v0.0.0...v0.0.1) (2026-10-29)


### Features

* provider block reason and stage on MageGenerationError ([#13](https://github.com/mage-space/mage-python/issues/13)) ([08fd987](https://github.com/mage-space/mage-python/commit/08fd98726c2f90cf2d8837b7b0b69855ad49a4bc))
* sync API spec ([#10](https://github.com/mage-space/mage-python/issues/10)) ([dfb3a85](https://github.com/mage-space/mage-python/commit/dfb3a85da67ae30cfc226b3e67c6517e7daa7d0c))
* sync API spec ([#3](https://github.com/mage-space/mage-python/issues/3)) ([20552d0](https://github.com/mage-space/mage-python/commit/20552d0a1b00588e20e1dc6411ee83af6afd2091))
* sync API spec ([#6](https://github.com/mage-space/mage-python/issues/6)) ([3c9c257](https://github.com/mage-space/mage-python/commit/3c9c257bc10932121a7fdd8d5059809a61a65934))


### Documentation

* sync API spec ([#1](https://github.com/mage-space/mage-python/issues/1)) ([390db48](https://github.com/mage-space/mage-python/commit/390db486919e589ca369564278d6b9b148509384))
