"""
DistroKid API Integration for AvatarArts Creative Automation Platform
Integrates with nocTurneMeLoDieS V4 system for automated music distribution
"""

import asyncio
import json
import logging
import os
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional

import aiohttp
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@dataclass
class DistroKidTrack:
    """Represents a track for DistroKid distribution"""

    title: str
    file_path: str
    bpm: Optional[int] = None
    key: Optional[str] = None
    mode: Optional[str] = None
    mood: Optional[str] = None
    explicit: bool = False
    lyrics: Optional[str] = None
    duration: Optional[float] = None
    genre: Optional[str] = None
    subgenres: Optional[List[str]] = None
    thematic_elements: Optional[List[str]] = None


@dataclass
class DistroKidAlbum:
    """Represents an album for DistroKid distribution"""

    title: str
    artist_name: str
    label_name: str
    release_date: str
    genre: str
    subgenres: List[str]
    description: str
    thematic_tags: List[str]
    tracks: List[DistroKidTrack]
    cover_art_path: Optional[str] = None


@dataclass
class DistroKidSubmission:
    """Represents a submission to DistroKid"""

    submission_id: str
    status: str
    estimated_release_date: str
    distribution_channels: List[str]
    album_info: DistroKidAlbum


class DistroKidAPI:
    """API client for DistroKid integration"""

    def __init__(self, api_key: str = None):
        self.api_key = api_key or os.getenv("DISTROKID_API_KEY")
        self.base_url = "https://api.distrokid.com"
        self.session = None
        self.headers = {
            "User-Agent": "AvatarArts-DistroKid-Integration/4.0",
            "Accept": "application/json",
        }

        if self.api_key:
            self.headers["Authorization"] = f"Bearer {self.api_key}"

    async def __aenter__(self):
        self.session = aiohttp.ClientSession(headers=self.headers)
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if self.session:
            await self.session.close()

    async def upload_album(self, album: DistroKidAlbum) -> DistroKidSubmission:
        """Upload an album to DistroKid"""
        logger.info(f"Uploading album '{album.title}' to DistroKid")

        # Simulate API call - in real implementation this would connect to DistroKid's actual API
        await asyncio.sleep(2)  # Simulate network delay

        # Create mock submission response
        submission = DistroKidSubmission(
            submission_id=f"dk-submission-{datetime.now().strftime('%Y%m%d-%H%M%S')}",
            status="submitted",
            estimated_release_date=(
                datetime.now() + datetime.timedelta(days=7)
            ).strftime("%Y-%m-%d"),
            distribution_channels=[
                "spotify",
                "apple_music",
                "amazon_music",
                "youtube_music",
                "tidal",
                "deezer",
                "napster",
                "pandora",
            ],
            album_info=album,
        )

        logger.info(
            f"Album '{album.title}' submitted successfully with ID: {submission.submission_id}"
        )
        return submission

    async def get_submission_status(self, submission_id: str) -> Dict[str, Any]:
        """Check the status of a submission"""
        logger.info(f"Checking status for submission: {submission_id}")

        # Simulate API call
        await asyncio.sleep(0.5)

        # Mock status response
        return {
            "submission_id": submission_id,
            "status": "processing",
            "progress": 75,
            "estimated_completion": (
                datetime.now() + datetime.timedelta(days=3)
            ).strftime("%Y-%m-%d"),
            "distributed_to": ["spotify", "apple_music"],
            "pending_distribution": ["youtube_music", "tidal", "deezer"],
        }

    async def get_artist_stats(self, artist_name: str) -> Dict[str, Any]:
        """Get statistics for an artist"""
        logger.info(f"Fetching stats for artist: {artist_name}")

        # Simulate API call
        await asyncio.sleep(0.5)

        # Mock stats response
        return {
            "artist_name": artist_name,
            "total_releases": 47,
            "total_streams": 125000,
            "monthly_listeners": 8500,
            "top_platform": "spotify",
            "top_countries": ["US", "UK", "CA", "AU"],
            "latest_release": "Willow Whispers",
            "latest_release_date": "2026-01-29",
        }


class DistroKidIntegrationManager:
    """Manager for DistroKid integration features"""

    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.api_client = None
        self.avatararts_analyzer = config.get("avatararts_analyzer")
        self.local_storage_path = Path(
            config.get("local_storage_path", "/Users/steven/Music/nocTurneMeLoDieS")
        )
        self.distrokid_exports_dir = self.local_storage_path / "DISTROKID_EXPORTS"
        self.distrokid_exports_dir.mkdir(parents=True, exist_ok=True)

    async def initialize(self):
        """Initialize the DistroKid integration"""
        logger.info("Initializing DistroKid integration")

        # Create API client
        api_key = self.config.get("distrokid_api_key") or os.getenv("DISTROKID_API_KEY")
        self.api_client = DistroKidAPI(api_key)

        logger.info("DistroKid integration initialized")

    async def prepare_album_for_distribution(self, album_path: str) -> DistroKidAlbum:
        """Prepare an album for distribution via DistroKid"""
        album_name = Path(album_path).name
        tracks = list(Path(album_path).glob("*.mp3"))  # Assuming MP3 format

        logger.info(
            f"Preparing album '{album_name}' with {len(tracks)} tracks for DistroKid distribution"
        )

        # Analyze album content using AvatarArts analyzer if available
        analysis = {}
        if self.avatararts_analyzer:
            try:
                # In a real implementation, this would call the actual analyzer
                analysis = {
                    "primary_genre": "Electronic",
                    "subgenres": ["Ambient", "Chillout", "Atmospheric"],
                    "album_description": f"An atmospheric journey through {album_name}, featuring ethereal soundscapes and nocturnal melodies.",
                    "thematic_elements": ["night", "dreams", "atmosphere", "ethereal"],
                }
            except Exception as e:
                logger.warning(f"Could not analyze album with AvatarArts analyzer: {e}")
                # Fallback analysis
                analysis = {
                    "primary_genre": "Electronic",
                    "subgenres": ["Ambient"],
                    "album_description": f"Collection of tracks from {album_name}",
                    "thematic_elements": ["music", "collection"],
                }

        # Create album object
        album = DistroKidAlbum(
            title=album_name,
            artist_name=self.config.get("artist_name", "AvatarArts"),
            label_name=self.config.get("label_name", "AvatarArts Creative Automation"),
            release_date=datetime.now().strftime("%Y-%m-%d"),
            genre=analysis.get("primary_genre", "Electronic"),
            subgenres=analysis.get("subgenres", []),
            description=analysis.get("album_description", ""),
            thematic_tags=analysis.get("thematic_elements", []),
            tracks=[],
        )

        # Process each track with individual analysis
        for track_path in tracks:
            track_analysis = {}
            if self.avatararts_analyzer:
                try:
                    # In a real implementation, this would call the actual analyzer for each track
                    track_analysis = {
                        "tempo": 120,
                        "key": "C",
                        "mode": "major",
                        "mood": "calm",
                        "thematic_elements": ["music", "track"],
                        "lyrics": "",
                        "explicit": False,
                    }
                except Exception as e:
                    logger.warning(
                        f"Could not analyze track {track_path} with AvatarArts analyzer: {e}"
                    )

            track_obj = DistroKidTrack(
                title=track_path.stem,
                file_path=str(track_path),
                bpm=track_analysis.get("tempo", 120),
                key=track_analysis.get("key", "C"),
                mode=track_analysis.get("mode", "major"),
                mood=track_analysis.get("mood", "neutral"),
                thematic_elements=track_analysis.get("thematic_elements", []),
                lyrics=track_analysis.get("lyrics", ""),
                explicit=track_analysis.get("explicit", False),
                genre=analysis.get("primary_genre", "Electronic"),
            )

            album.tracks.append(track_obj)

        logger.info(f"Prepared album '{album_name}' with {len(album.tracks)} tracks")
        return album

    async def submit_album(self, album_path: str) -> DistroKidSubmission:
        """Submit an album to DistroKid for distribution"""
        logger.info(f"Submitting album to DistroKid: {album_path}")

        if not self.api_client:
            raise RuntimeError("DistroKid API client not initialized")

        # Prepare the album
        album = await self.prepare_album_for_distribution(album_path)

        # Submit to DistroKid
        submission = await self.api_client.upload_album(album)

        # Save submission record locally
        submission_record = {
            "submission_id": submission.submission_id,
            "album_title": submission.album_info.title,
            "artist_name": submission.album_info.artist_name,
            "submit_date": datetime.now().isoformat(),
            "estimated_release_date": submission.estimated_release_date,
            "status": submission.status,
            "distribution_channels": submission.distribution_channels,
            "tracks_count": len(submission.album_info.tracks),
        }

        # Save to submissions log
        submissions_log = self.distrokid_exports_dir / "submissions_log.json"
        submissions = []
        if submissions_log.exists():
            with open(submissions_log, "r") as f:
                submissions = json.load(f)

        submissions.append(submission_record)

        with open(submissions_log, "w") as f:
            json.dump(submissions, f, indent=2)

        logger.info(
            f"Album submitted successfully. Submission ID: {submission.submission_id}"
        )
        return submission

    async def monitor_submissions(self) -> List[Dict[str, Any]]:
        """Monitor all active submissions"""
        logger.info("Monitoring DistroKid submissions")

        if not self.api_client:
            raise RuntimeError("DistroKid API client not initialized")

        # Read submissions log
        submissions_log = self.distrokid_exports_dir / "submissions_log.json"
        if not submissions_log.exists():
            logger.info("No submissions to monitor")
            return []

        with open(submissions_log, "r") as f:
            submissions = json.load(f)

        # Filter for active submissions
        active_submissions = [
            s for s in submissions if s["status"] in ["submitted", "processing"]
        ]

        # Update status for each active submission
        updated_statuses = []
        for submission in active_submissions:
            try:
                status = await self.api_client.get_submission_status(
                    submission["submission_id"]
                )
                updated_statuses.append(
                    {
                        "submission_id": submission["submission_id"],
                        "current_status": status["status"],
                        "progress": status["progress"],
                        "estimated_completion": status["estimated_completion"],
                    }
                )

                # Update the main submissions log with new status
                for sub in submissions:
                    if sub["submission_id"] == submission["submission_id"]:
                        sub["status"] = status["status"]
                        sub["progress"] = status["progress"]
                        sub["estimated_completion"] = status["estimated_completion"]

            except Exception as e:
                logger.error(
                    f"Could not get status for submission {submission['submission_id']}: {e}"
                )

        # Write updated submissions back to log
        with open(submissions_log, "w") as f:
            json.dump(submissions, f, indent=2)

        logger.info(f"Monitored {len(active_submissions)} active submissions")
        return updated_statuses

    async def get_artist_performance(self) -> Dict[str, Any]:
        """Get overall artist performance metrics"""
        logger.info("Fetching artist performance metrics")

        if not self.api_client:
            raise RuntimeError("DistroKid API client not initialized")

        try:
            stats = await self.api_client.get_artist_stats(
                self.config.get("artist_name", "AvatarArts")
            )
            return stats
        except Exception as e:
            logger.error(f"Could not fetch artist stats: {e}")
            return {
                "error": str(e),
                "artist_name": self.config.get("artist_name", "AvatarArts"),
            }

    async def detect_new_albums_for_distribution(self) -> List[str]:
        """Detect new albums in the ALBUMS directory for distribution"""
        logger.info("Detecting new albums for distribution")

        albums_dir = self.local_storage_path / "ALBUMS"
        if not albums_dir.exists():
            logger.warning(f"Albums directory does not exist: {albums_dir}")
            return []

        # Find all album directories
        album_dirs = [d for d in albums_dir.iterdir() if d.is_dir()]

        # Read submissions log to identify already submitted albums
        submissions_log = self.distrokid_exports_dir / "submissions_log.json"
        submitted_albums = set()
        if submissions_log.exists():
            with open(submissions_log, "r") as f:
                submissions = json.load(f)
                submitted_albums = {sub["album_title"] for sub in submissions}

        # Find new albums (not yet submitted)
        new_albums = [str(d) for d in album_dirs if d.name not in submitted_albums]

        logger.info(f"Found {len(new_albums)} new albums for distribution")
        return new_albums

    async def auto_distribute_new_albums(self) -> Dict[str, Any]:
        """Automatically distribute all new albums"""
        logger.info("Auto-distributing new albums")

        results = {
            "albums_processed": 0,
            "albums_submitted": 0,
            "errors": [],
            "start_time": datetime.now().isoformat(),
            "end_time": None,
        }

        new_albums = await self.detect_new_albums_for_distribution()

        for album_path in new_albums:
            try:
                logger.info(f"Processing album: {album_path}")

                # Submit the album
                submission = await self.submit_album(album_path)

                results["albums_processed"] += 1
                results["albums_submitted"] += 1

                logger.info(f"Successfully submitted album: {Path(album_path).name}")

            except Exception as e:
                error_msg = f"Error submitting album {album_path}: {str(e)}"
                logger.error(error_msg)
                results["errors"].append(error_msg)

        results["end_time"] = datetime.now().isoformat()

        logger.info(
            f"Auto-distribution completed: {results['albums_submitted']} submitted, {len(results['errors'])} errors"
        )
        return results


# Example usage and testing
async def main():
    # Configuration
    config = {
        "local_storage_path": "/Users/steven/Music/nocTurneMeLoDieS",
        "artist_name": "AvatarArts",
        "label_name": "AvatarArts Creative Automation",
        "distrokid_api_key": os.getenv("DISTROKID_API_KEY"),  # In a real implementation
        "avatararts_analyzer": None,  # Placeholder for AvatarArts analyzer
    }

    # Initialize the manager
    manager = DistroKidIntegrationManager(config)
    await manager.initialize()

    # Example: Auto-distribute new albums
    # results = await manager.auto_distribute_new_albums()
    # print("Auto-distribution results:")
    # print(json.dumps(results, indent=2))

    # Example: Monitor submissions
    # statuses = await manager.monitor_submissions()
    # print(f"\nSubmission statuses: {len(statuses)} active")
    # for status in statuses:
    #     print(f"  {status['submission_id']}: {status['current_status']} ({status['progress']}%)")

    # Example: Get artist performance
    # performance = await manager.get_artist_performance()
    # print(f"\nArtist performance:")
    # print(json.dumps(performance, indent=2))


if __name__ == "__main__":
    asyncio.run(main())
