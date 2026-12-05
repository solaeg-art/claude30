"use client";

import { useCallback, useEffect, useRef, useState } from "react";
import { ROOM_TYPES, STYLES, MAX_UPLOAD_BYTES, MESSAGES } from "@/lib/stage-options";

type Status = "idle" | "loading" | "done" | "error";

const ACCEPTED_TYPES = ["image/jpeg", "image/png", "image/webp"];

export default function Page() {
  const [file, setFile] = useState<File | null>(null);
  const [roomType, setRoomType] = useState("");
  const [style, setStyle] = useState("");
  const [status, setStatus] = useState<Status>("idle");
  const [errorMsg, setErrorMsg] = useState("");
  const [resultUrl, setResultUrl] = useState<string | null>(null);
  const [hydrated, setHydrated] = useState(false);
  const resultRef = useRef<HTMLDivElement | null>(null);
  const urlRef = useRef<string | null>(null);

  useEffect(() => {
    // Marks that React has taken over, so tests can wait before interacting.
    setHydrated(true);
    // Free the memory of the previous preview when a new one replaces it.
    return () => {
      if (urlRef.current) URL.revokeObjectURL(urlRef.current);
    };
  }, []);

  const rememberResult = useCallback((blob: Blob) => {
    if (urlRef.current) URL.revokeObjectURL(urlRef.current);
    const url = URL.createObjectURL(blob);
    urlRef.current = url;
    setResultUrl(url);
  }, []);

  function onFileChosen(event: React.ChangeEvent<HTMLInputElement>) {
    const chosen = event.target.files?.[0] ?? null;
    // A file that fails the checks does not count as chosen: `file` stays
    // unset, so the submit button remains disabled until a usable photo is
    // picked (with the same room type and style).
    setFile(null);
    setErrorMsg("");
    setStatus("idle");
    if (!chosen) return;
    // Quick checks on the phone first, so a bad file does not use data.
    if (!ACCEPTED_TYPES.includes(chosen.type)) {
      setErrorMsg(MESSAGES.wrongType);
      setStatus("error");
      return;
    }
    if (chosen.size > MAX_UPLOAD_BYTES) {
      setErrorMsg(MESSAGES.tooLarge);
      setStatus("error");
      return;
    }
    setFile(chosen);
  }

  async function onSubmit(event: React.FormEvent) {
    event.preventDefault();
    if (!file || !roomType || !style || status === "loading") return;

    // These checks ran when the file was chosen; kept as a safety net.
    if (!ACCEPTED_TYPES.includes(file.type)) {
      setErrorMsg(MESSAGES.wrongType);
      setStatus("error");
      return;
    }
    if (file.size > MAX_UPLOAD_BYTES) {
      setErrorMsg(MESSAGES.tooLarge);
      setStatus("error");
      return;
    }

    setStatus("loading");
    setErrorMsg("");
    try {
      const form = new FormData();
      form.append("photo", file);
      form.append("roomType", roomType);
      form.append("style", style);
      const response = await fetch("/api/stage", { method: "POST", body: form });
      if (!response.ok) {
        const body = (await response.json().catch(() => null)) as { error?: string } | null;
        setErrorMsg(body?.error ?? MESSAGES.stagingFailed);
        setStatus("error");
        return;
      }
      rememberResult(await response.blob());
      setStatus("done");
    } catch {
      setErrorMsg(MESSAGES.stagingFailed);
      setStatus("error");
    }
  }

  function onRetry() {
    setErrorMsg("");
    setStatus("idle");
  }

  const canSubmit = Boolean(file) && roomType !== "" && style !== "" && status !== "loading";

  return (
    <main className="main" data-hydrated={hydrated ? "true" : undefined}>
      <h1>Stage an empty room</h1>
      <p className="intro">
        Upload a photo of an empty room and get back a furnished version to show your clients.
      </p>
      <p className="reminder" role="note">
        Do not upload photos with people or documents.
      </p>

      <form onSubmit={onSubmit}>
        <fieldset className="block">
          <legend>1. Room photo</legend>
          <label className="file-button" htmlFor="photo-input">
            {file ? file.name : "Choose photo"}
          </label>
          <input
            id="photo-input"
            className="visually-hidden-input"
            type="file"
            accept="image/jpeg,image/png,image/webp"
            onChange={onFileChosen}
          />
        </fieldset>

        <fieldset className="block">
          <legend>2. Room type</legend>
          <div className="options" role="radiogroup" aria-label="Room type">
            {ROOM_TYPES.map((option) => (
              <label key={option.id} className="option">
                <input
                  type="radio"
                  name="roomType"
                  value={option.id}
                  checked={roomType === option.id}
                  onChange={() => setRoomType(option.id)}
                />
                {option.label}
              </label>
            ))}
          </div>
        </fieldset>

        <fieldset className="block">
          <legend>3. Style</legend>
          <div className="options" role="radiogroup" aria-label="Style">
            {STYLES.map((option) => (
              <label key={option.id} className="option">
                <input
                  type="radio"
                  name="style"
                  value={option.id}
                  checked={style === option.id}
                  onChange={() => setStyle(option.id)}
                />
                {option.label}
              </label>
            ))}
          </div>
        </fieldset>

        <button className="submit" type="submit" disabled={!canSubmit}>
          {status === "loading" ? "Staging…" : "Stage this room"}
        </button>
      </form>

      <div aria-live="polite">
        {status === "loading" && <p className="loading">Staging your photo…</p>}

        {status === "error" && (
          <div className="error-box">
            <p className="error-message" role="alert">
              {errorMsg}
            </p>
            <button className="retry" type="button" onClick={onRetry}>
              Try again
            </button>
          </div>
        )}

        {status === "done" && resultUrl && (
          <div className="result" ref={resultRef}>
            <h2>Your staged room</h2>
            {/* eslint-disable-next-line @next/next/no-img-element -- small dynamic blob, no optimisation needed */}
            <img className="result-image" src={resultUrl} alt="Your room staged with furniture, with a Virtually staged label" />
            <a className="download" href={resultUrl} download="virtually-staged.jpg">
              Download photo
            </a>
            <p className="result-note">
              This image is a demo. The real AI service is not set up yet.
            </p>
          </div>
        )}
      </div>
    </main>
  );
}
