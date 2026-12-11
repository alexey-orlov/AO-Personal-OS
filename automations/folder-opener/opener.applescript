-- Folder Opener: opens aofolder:<path> links in Finder.
-- <path> is percent-encoded and relative to the SoftServe OneDrive root
-- (~/Library/CloudStorage/OneDrive-SoftServe,Inc/). Only an existing folder
-- under that root opens; any other link is ignored, so a web page can do no
-- more with this scheme than open a Finder window on one of those folders.
-- Every link handled leaves one line in ~/Library/Logs/folder-opener.log.
use AppleScript version "2.4"
use framework "Foundation"
use scripting additions

property rootRel : "Library/CloudStorage/OneDrive-SoftServe,Inc/"

on open location theURL
	set u to current application's NSString's stringWithString:theURL
	if not ((u's lowercaseString()'s hasPrefix:"aofolder:") as boolean) then return my ignore("not an aofolder link", theURL)
	set decoded to (u's substringFromIndex:9)'s stringByRemovingPercentEncoding()
	if decoded is missing value then return my ignore("bad encoding", theURL)
	set rel to decoded as text
	if rel starts with "//" then
		if (length of rel) < 3 then return my ignore("empty path", theURL)
		set rel to text 3 thru -1 of rel
	end if
	if rel is "" or rel starts with "/" or rel contains ".." then return my ignore("path outside the OneDrive root", theURL)
	set fullPath to (POSIX path of (path to home folder)) & rootRel & rel
	set fm to current application's NSFileManager's defaultManager()
	set {found, isDir} to fm's fileExistsAtPath:fullPath isDirectory:(reference)
	if not ((found as boolean) and (isDir as boolean)) then return my ignore("no such folder", theURL)
	do shell script "open " & quoted form of fullPath
	my logLine("opened " & fullPath)
end open location

on ignore(why, theURL)
	my logLine("ignored (" & why & "): " & theURL)
end ignore

on logLine(msg)
	try
		set logPath to (POSIX path of (path to home folder)) & "Library/Logs/folder-opener.log"
		do shell script "printf '%s %s\\n' \"$(date '+%Y-%m-%d %H:%M:%S')\" " & quoted form of msg & " >> " & quoted form of logPath
	end try
end logLine

on run
	-- Started by hand: nothing to do. The app only answers aofolder: links.
end run
