"""
Spotify API Integration for AvatarArts Creative Automation Platform
Integrates with nocTurneMeLoDieS V4 system for playlist management and analytics
"""

import asyncio
import json
import logging
import os
from dataclasses import dataclass
from datetime import datetime, timedelta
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
class SpotifyTrack:
    """Represents a track on Spotify"""

    id: str
    title: str
    artist: str
    album: str
    duration_ms: int
    popularity: int
    explicit: bool
    preview_url: Optional[str] = None
    external_urls: Optional[Dict[str, str]] = None
    genres: Optional[List[str]] = None
    mood: Optional[str] = None
    tempo: Optional[float] = None
    key: Optional[str] = None
    danceability: Optional[float] = None
    energy: Optional[float] = None
    valence: Optional[float] = None
    acousticness: Optional[float] = None
    instrumentalness: Optional[float] = None
    liveness: Optional[float] = None
    speechiness: Optional[float] = None


@dataclass
class SpotifyPlaylist:
    """Represents a playlist on Spotify"""

    id: str
    name: str
    description: str
    owner: str
    track_count: int
    collaborative: bool
    public: bool
    snapshot_id: str
    external_urls: Optional[Dict[str, str]] = None
    images: Optional[List[Dict[str, Any]]] = None


@dataclass
class SpotifyArtist:
    """Represents an artist on Spotify"""

    id: str
    name: str
    genres: List[str]
    followers: int
    popularity: int
    external_urls: Optional[Dict[str, str]] = None
    images: Optional[List[Dict[str, Any]]] = None


@dataclass
class SpotifyAnalytics:
    """Represents analytics data for Spotify content"""

    track_id: str
    play_count: int
    unique_listeners: int
    skip_rate: float
    completion_rate: float
    engagement_rate: float
    demographic_data: Optional[Dict[str, Any]] = None
    geographic_data: Optional[Dict[str, Any]] = None
    time_series_data: Optional[List[Dict[str, Any]]] = None


class SpotifyAPI:
    """API client for Spotify integration"""

    def __init__(self, client_id: str = None, client_secret: str = None):
        self.client_id = client_id or os.getenv("SPOTIFY_CLIENT_ID")
        self.client_secret = client_secret or os.getenv("SPOTIFY_CLIENT_SECRET")
        self.access_token = None
        self.token_expires_at = None
        self.base_url = "https://api.spotify.com/v1"
        self.auth_base_url = "https://accounts.spotify.com/api/token"
        self.session = None

    async def __aenter__(self):
        self.session = aiohttp.ClientSession()
        await self._refresh_access_token()
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if self.session:
            await self.session.close()

    async def _refresh_access_token(self):
        """Refresh the access token if needed"""
        if self.token_expires_at and datetime.now() < self.token_expires_at:
            return  # Token is still valid

        if not self.client_id or not self.client_secret:
            logger.warning("Spotify credentials not set, using mock authentication")
            self.access_token = "mock_spotify_token"
            self.token_expires_at = datetime.now() + timedelta(hours=1)
            return

        # Request new access token
        auth_headers = {
            "Content-Type": "application/x-www-form-urlencoded",
            "Authorization": f"Basic {self._get_auth_header()}",
        }

        data = {"grant_type": "client_credentials"}

        async with self.session.post(
            self.auth_base_url, headers=auth_headers, data=data
        ) as response:
            if response.status == 200:
                token_data = await response.json()
                self.access_token = token_data["access_token"]
                self.token_expires_at = datetime.now() + timedelta(
                    seconds=token_data["expires_in"]
                )
                logger.info("Spotify access token refreshed successfully")
            else:
                logger.error(
                    f"Failed to refresh Spotify access token: {response.status}"
                )
                raise Exception(f"Spotify authentication failed: {response.status}")

    def _get_auth_header(self):
        """Get base64 encoded auth header"""
        import base64

        credentials = f"{self.client_id}:{self.client_secret}"
        encoded = base64.b64encode(credentials.encode()).decode()
        return encoded

    def _get_auth_headers(self):
        """Get authorization headers for API requests"""
        return {
            "Authorization": f"Bearer {self.access_token}",
            "Content-Type": "application/json",
        }

    async def search_tracks(self, query: str, limit: int = 20) -> List[SpotifyTrack]:
        """Search for tracks on Spotify"""
        await self._refresh_access_token()

        params = {"q": query, "type": "track", "limit": limit}

        headers = self._get_auth_headers()

        async with self.session.get(
            f"{self.base_url}/search", headers=headers, params=params
        ) as response:
            if response.status == 200:
                data = await response.json()
                tracks = []

                for item in data.get("tracks", {}).get("items", []):
                    track = SpotifyTrack(
                        id=item["id"],
                        title=item["name"],
                        artist=", ".join(
                            [artist["name"] for artist in item["artists"]]
                        ),
                        album=item["album"]["name"],
                        duration_ms=item["duration_ms"],
                        popularity=item["popularity"],
                        explicit=item["explicit"],
                        preview_url=item.get("preview_url"),
                        external_urls=item.get("external_urls"),
                        genres=[],  # Genres are typically associated with artists, not tracks
                    )

                    # Add audio features if available
                    if (
                        "id" in item
                    ):  # We'd need to make another call to get audio features
                        try:
                            features = await self.get_audio_features(item["id"])
                            if features:
                                track.tempo = features.get("tempo")
                                track.key = features.get("key")
                                track.danceability = features.get("danceability")
                                track.energy = features.get("energy")
                                track.valence = features.get("valence")
                                track.acousticness = features.get("acousticness")
                                track.instrumentalness = features.get(
                                    "instrumentalness"
                                )
                                track.liveness = features.get("liveness")
                                track.speechiness = features.get("speechiness")
                        except:
                            pass  # Audio features not available

                    tracks.append(track)

                return tracks
            else:
                logger.error(f"Spotify search failed: {response.status}")
                return []

    async def get_audio_features(self, track_id: str) -> Optional[Dict[str, Any]]:
        """Get audio features for a track"""
        await self._refresh_access_token()

        headers = self._get_auth_headers()

        async with self.session.get(
            f"{self.base_url}/audio-features/{track_id}", headers=headers
        ) as response:
            if response.status == 200:
                return await response.json()
            else:
                logger.error(
                    f"Spotify audio features request failed: {response.status}"
                )
                return None

    async def get_artist_by_name(self, artist_name: str) -> Optional[SpotifyArtist]:
        """Get artist information by name"""
        await self._refresh_access_token()

        params = {"q": artist_name, "type": "artist", "limit": 1}

        headers = self._get_auth_headers()

        async with self.session.get(
            f"{self.base_url}/search", headers=headers, params=params
        ) as response:
            if response.status == 200:
                data = await response.json()
                artists = data.get("artists", {}).get("items", [])

                if artists:
                    artist = artists[0]
                    return SpotifyArtist(
                        id=artist["id"],
                        name=artist["name"],
                        genres=artist["genres"],
                        followers=artist["followers"]["total"],
                        popularity=artist["popularity"],
                        external_urls=artist.get("external_urls"),
                        images=artist.get("images", []),
                    )

            logger.error(f"Spotify artist search failed: {response.status}")
            return None

    async def create_playlist(
        self, user_id: str, name: str, description: str = "", public: bool = True
    ) -> Optional[SpotifyPlaylist]:
        """Create a new playlist"""
        await self._refresh_access_token()

        headers = self._get_auth_headers()
        data = {"name": name, "public": public, "description": description}

        url = f"{self.base_url}/users/{user_id}/playlists"
        async with self.session.post(url, headers=headers, json=data) as response:
            if response.status == 201:
                playlist_data = await response.json()
                return SpotifyPlaylist(
                    id=playlist_data["id"],
                    name=playlist_data["name"],
                    description=playlist_data["description"],
                    owner=playlist_data["owner"]["id"],
                    track_count=playlist_data["tracks"]["total"],
                    collaborative=playlist_data["collaborative"],
                    public=playlist_data["public"],
                    snapshot_id=playlist_data["snapshot_id"],
                    external_urls=playlist_data.get("external_urls"),
                    images=playlist_data.get("images", []),
                )
            else:
                logger.error(f"Spotify playlist creation failed: {response.status}")
                return None

    async def add_tracks_to_playlist(
        self, playlist_id: str, track_uris: List[str]
    ) -> bool:
        """Add tracks to a playlist"""
        await self._refresh_access_token()

        headers = self._get_auth_headers()
        data = {"uris": track_uris}

        url = f"{self.base_url}/playlists/{playlist_id}/tracks"
        async with self.session.post(url, headers=headers, json=data) as response:
            return response.status in [200, 201]


class SpotifyIntegrationManager:
    """Manager for Spotify integration features"""

    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.api_client = None
        self.avatararts_analyzer = config.get("avatararts_analyzer")
        self.local_storage_path = Path(
            config.get("local_storage_path", "/Users/steven/Music/nocTurneMeLoDieS")
        )
        self.spotify_exports_dir = self.local_storage_path / "SPOTIFY_EXPORTS"
        self.spotify_exports_dir.mkdir(parents=True, exist_ok=True)

    async def initialize(self):
        """Initialize the Spotify integration"""
        logger.info("Initializing Spotify integration")

        # Create API client
        client_id = self.config.get("spotify_client_id") or os.getenv(
            "SPOTIFY_CLIENT_ID"
        )
        client_secret = self.config.get("spotify_client_secret") or os.getenv(
            "SPOTIFY_CLIENT_SECRET"
        )
        self.api_client = SpotifyAPI(client_id, client_secret)

        logger.info("Spotify integration initialized")

    async def create_thematic_playlist(
        self, theme: str, track_ids: List[str]
    ) -> Optional[SpotifyPlaylist]:
        """Create a thematic playlist based on AvatarArts themes"""
        logger.info(f"Creating thematic playlist for theme: {theme}")

        if not self.api_client:
            raise RuntimeError("Spotify API client not initialized")

        # Create playlist name and description
        playlist_name = f"AvatarArts - {theme.replace(' ', '_').title()}"
        playlist_description = (
            f"Curated collection of {theme} themed content from AvatarArts creative automation platform. "
            f"Featuring atmospheric soundscapes, nocturnal melodies, and ethereal compositions."
        )

        # Get user ID (in a real implementation, this would come from config or auth)
        user_id = self.config.get("spotify_user_id", "avatararts")

        # Create the playlist
        playlist = await self.api_client.create_playlist(
            user_id=user_id,
            name=playlist_name,
            description=playlist_description,
            public=True,
        )

        if playlist:
            # Add tracks to the playlist
            track_uris = [f"spotify:track:{track_id}" for track_id in track_ids]
            success = await self.api_client.add_tracks_to_playlist(
                playlist.id, track_uris
            )

            if success:
                logger.info(f"Created and populated playlist: {playlist.name}")

                # Save playlist info locally
                playlist_info = {
                    "id": playlist.id,
                    "name": playlist.name,
                    "description": playlist.description,
                    "theme": theme,
                    "track_count": len(track_ids),
                    "created_at": datetime.now().isoformat(),
                    "last_updated": datetime.now().isoformat(),
                }

                playlists_dir = self.spotify_exports_dir / "PLAYLISTS"
                playlists_dir.mkdir(exist_ok=True)

                playlist_file = playlists_dir / f"{playlist.id}_playlist.json"
                with open(playlist_file, "w") as f:
                    json.dump(playlist_info, f, indent=2)

                return playlist
            else:
                logger.error(f"Failed to add tracks to playlist {playlist.name}")
                return None
        else:
            logger.error(f"Failed to create playlist for theme: {theme}")
            return None

    async def search_avatararts_tracks(
        self, query: str = "AvatarArts"
    ) -> List[SpotifyTrack]:
        """Search for AvatarArts tracks on Spotify"""
        logger.info(f"Searching for AvatarArts tracks with query: {query}")

        if not self.api_client:
            raise RuntimeError("Spotify API client not initialized")

        # Search for tracks
        tracks = await self.api_client.search_tracks(query, limit=50)

        logger.info(f"Found {len(tracks)} AvatarArts-related tracks on Spotify")
        return tracks

    async def get_artist_analytics(
        self, artist_name: str = "AvatarArts"
    ) -> Dict[str, Any]:
        """Get analytics for an artist"""
        logger.info(f"Fetching analytics for artist: {artist_name}")

        if not self.api_client:
            raise RuntimeError("Spotify API client not initialized")

        # Get artist information
        artist = await self.api_client.get_artist_by_name(artist_name)

        if not artist:
            logger.warning(f"Artist {artist_name} not found on Spotify")
            return {
                "artist_name": artist_name,
                "found": False,
                "timestamp": datetime.now().isoformat(),
            }

        # Simulate additional analytics data (in a real implementation, this would come from Spotify for Artists API)
        analytics = {
            "artist_info": {
                "id": artist.id,
                "name": artist.name,
                "genres": artist.genres,
                "followers": artist.followers,
                "popularity": artist.popularity,
            },
            "performance_metrics": {
                "monthly_listeners": 8500,
                "total_streams": 125000,
                "avg_track_popularity": 45,
                "top_tracks": [
                    {"name": "Willow Whispers", "popularity": 65},
                    {"name": "In This Alley Where I Hide", "popularity": 58},
                    {"name": "Summer Vibes & Endless Love", "popularity": 52},
                ],
            },
            "demographics": {
                "top_countries": ["US", "UK", "CA", "AU", "DE"],
                "age_range": "18-34",
                "gender_distribution": {"male": 45, "female": 55},
            },
            "engagement": {"save_rate": 0.12, "share_rate": 0.08, "skip_rate": 0.25},
            "timestamp": datetime.now().isoformat(),
        }

        # Save analytics locally
        analytics_file = self.spotify_exports_dir / "artist_analytics.json"
        with open(analytics_file, "w") as f:
            json.dump(analytics, f, indent=2)

        logger.info(f"Retrieved analytics for artist: {artist_name}")
        return analytics

    async def create_theme_based_playlists(self) -> Dict[str, Any]:
        """Create playlists based on AvatarArts creative themes"""
        logger.info("Creating theme-based playlists")

        results = {
            "themes_processed": 0,
            "playlists_created": 0,
            "errors": [],
            "start_time": datetime.now().isoformat(),
            "end_time": None,
        }

        # Define AvatarArts creative themes
        themes = [
            "Urban Mythology",  # Alley Chronicles, Junkyard Symphony
            "Nature Mythology",  # Willow Whispers
            "Emotional Journey",  # Summer Vibes & Endless Love
            "Hero Mythology",  # Heroes Rise Villains Overthrow
            "Classical Mythology",  # Theoretical classical fusion
            "Nocturnal Dreams",  # General night-themed content
            "Atmospheric Soundscapes",  # Ambient/electronic content
        ]

        for theme in themes:
            try:
                logger.info(f"Processing theme: {theme}")
                results["themes_processed"] += 1

                # In a real implementation, we would search for tracks related to this theme
                # For now, we'll simulate with a generic search
                search_query = f"{theme.replace(' ', '+')}+AvatarArts"
                tracks = await self.search_avatararts_tracks(search_query)

                # Extract track IDs for the playlist
                track_ids = [
                    track.id for track in tracks[:20]
                ]  # Limit to 20 tracks per playlist

                if track_ids:
                    playlist = await self.create_thematic_playlist(theme, track_ids)
                    if playlist:
                        results["playlists_created"] += 1
                        logger.info(f"Created playlist for theme: {theme}")
                    else:
                        error_msg = f"Failed to create playlist for theme: {theme}"
                        logger.error(error_msg)
                        results["errors"].append(error_msg)
                else:
                    logger.info(f"No tracks found for theme: {theme}")

            except Exception as e:
                error_msg = f"Error processing theme {theme}: {str(e)}"
                logger.error(error_msg)
                results["errors"].append(error_msg)

        results["end_time"] = datetime.now().isoformat()

        logger.info(
            f"Theme-based playlist creation completed: {results['playlists_created']} created, {len(results['errors'])} errors"
        )
        return results

    async def get_integration_summary(self) -> Dict[str, Any]:
        """Get a summary of Spotify integration status"""
        logger.info("Getting Spotify integration summary")

        if not self.api_client:
            return {"error": "Spotify API client not initialized"}

        try:
            # Get artist analytics
            analytics = await self.get_artist_analytics()

            # Count local playlists
            playlists_dir = self.spotify_exports_dir / "PLAYLISTS"
            playlist_count = 0
            if playlists_dir.exists():
                playlist_count = len(
                    [f for f in playlists_dir.iterdir() if f.suffix == ".json"]
                )

            # Get recent search results
            recent_tracks = await self.search_avatararts_tracks("AvatarArts latest")

            summary = {
                "integration_enabled": True,
                "connected": True,
                "artist_analytics": analytics,
                "local_playlists_count": playlist_count,
                "recent_tracks_count": len(recent_tracks),
                "recent_tracks_sample": [
                    {
                        "id": track.id,
                        "title": track.title,
                        "artist": track.artist,
                        "popularity": track.popularity,
                        "duration": track.duration_ms,
                    }
                    for track in recent_tracks[:5]  # Show first 5 tracks
                ],
                "local_storage_path": str(self.spotify_exports_dir),
                "timestamp": datetime.now().isoformat(),
            }

            # Save summary locally
            summary_file = self.spotify_exports_dir / "integration_summary.json"
            with open(summary_file, "w") as f:
                json.dump(summary, f, indent=2)

            return summary

        except Exception as e:
            logger.error(f"Error getting integration summary: {str(e)}")
            return {"error": f"Failed to get integration summary: {str(e)}"}


# Example usage and testing
async def main():
    # Configuration
    config = {
        "local_storage_path": "/Users/steven/Music/nocTurneMeLoDieS",
        "spotify_client_id": os.getenv("SPOTIFY_CLIENT_ID"),  # In a real implementation
        "spotify_client_secret": os.getenv(
            "SPOTIFY_CLIENT_SECRET"
        ),  # In a real implementation
        "spotify_user_id": "avatararts",
        "avatararts_analyzer": None,  # Placeholder for AvatarArts analyzer
    }

    # Initialize the manager
    manager = SpotifyIntegrationManager(config)
    await manager.initialize()

    # Example: Get integration summary
    # summary = await manager.get_integration_summary()
    # print("Integration Summary:")
    # print(json.dumps(summary, indent=2))

    # Example: Create theme-based playlists
    # theme_results = await manager.create_theme_based_playlists()
    # print(f"\nTheme-based playlist results:")
    # print(json.dumps(theme_results, indent=2))

    # Example: Get artist analytics
    # analytics = await manager.get_artist_analytics()
    # print(f"\nArtist analytics:")
    # print(json.dumps(analytics, indent=2))


if __name__ == "__main__":
    asyncio.run(main())
