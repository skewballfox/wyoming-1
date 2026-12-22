# Protocol Definition

OpenAPI 3.2 definitions of the Wyoming protocol events, for generating bindings. See the [main README](../README.md) for the event flow. The optional HTTP servers are defined separately, in [wyoming/http/conf](../wyoming/http/conf).

| File                               | Contents                                                      |
|------------------------------------|---------------------------------------------------------------|
| [info.yaml](info.yaml)             | `describe`, `info`, `select-program`, and the service types   |
| [audio.yaml](audio.yaml)           | Audio streams and `played`                                    |
| [asr.yaml](asr.yaml)               | Speech to text                                                |
| [tts.yaml](tts.yaml)               | Text to speech                                                |
| [wake.yaml](wake.yaml)             | Wake word detection                                           |
| [vad.yaml](vad.yaml)               | Voice activity detection                                      |
| [intent.yaml](intent.yaml)         | Intent recognition                                            |
| [handle.yaml](handle.yaml)         | Intent handling                                               |
| [satellite.yaml](satellite.yaml)   | Voice satellites and pipelines                                |
| [timer.yaml](timer.yaml)           | Voice timers                                                  |
| [common.yaml](common.yaml)         | `ping`, `pong`, `error`, and `user-event`                     |

A program only needs the files for the services that it provides or uses. The files reference each other, so generating bindings from `tts.yaml` also generates the types it needs from the other files.

Each file has a schema for any event of its group, including the events from other files that are used together with it (e.g. `TtsEvent` in `tts.yaml`).

## Format

An event is a line of JSON (the header), followed by optional data and an optional binary payload. The header has these fields besides `type` and `data`:

* `version` - version of the sender's Wyoming library (string, optional)
* `data_length` - bytes of JSON data after the header (int, optional)
    * The JSON object is merged on top of `data`
* `payload_length` - bytes of binary payload after the data (int, optional)

The schemas describe an event after its data has been merged. Reading and writing this format is not part of the generated bindings.

## Conventions

* Properties of an event's data are listed in the order they are sent
* An optional property that may be null is always sent, as null if it is not set
* Any other optional property is left out if it is not set
* A property with a default is always sent
* An optional array with `minItems: 1` is left out if it is empty
* A receiver treats a missing optional property as not set, and ignores events that it does not know
* `x-payload` describes the binary payload of an event
    * This is not part of OpenAPI, so generators ignore it
